import yfinance as yf
import pandas as pd
import numpy as np

class TradingStrategy:
    def __init__(self, symbol, start_date, end_date, capital=5000):
        self.symbol = symbol
        self.start_date = start_date
        self.end_date = end_date
        self.capital = capital
        self.position = 0        # number of shares held
        self.cash = capital
        self.buy_price = 0
        self.trades = []

    def download_data(self):
        df = yf.download(self.symbol, start=self.start_date, end=self.end_date)

        # Flatten multi-level columns if present
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        df = df[~df.index.duplicated(keep='first')]
        df = df.ffill()

        self.data = df


    def calculate_indicators(self):
        self.data['MA50'] = self.data['Close'].rolling(window=50).mean()
        self.data['MA200'] = self.data['Close'].rolling(window=200).mean()

    def apply_strategy(self):
        self.data['Signal'] = 0
        self.data.loc[self.data['MA50'] > self.data['MA200'], 'Signal'] = 1
        self.data['Position_Change'] = self.data['Signal'].diff()

        for date, row in self.data.iterrows():
            price = row['Close']

            # Buy when golden cross
            if row['Position_Change'] == 1 and self.position == 0:
                qty = int(self.cash // price)
                if qty > 0:
                    self.position = qty
                    self.buy_price = price
                    self.cash -= qty * price
                    self.trades.append((date, 'BUY', price, qty))

            # Sell if reverse golden cross occurs
            elif row['Position_Change'] == -1 and self.position > 0:
                self.cash += self.position * price
                self.trades.append((date, 'SELL', price, self.position))
                self.position = 0

        # Force close position on last row
        if self.position > 0:
            last_price = self.data.iloc[-1]['Close']
            self.cash += self.position * last_price
            self.trades.append((self.data.index[-1], 'FORCE SELL', last_price, self.position))
            self.position = 0

    def evaluate_performance(self):
        profit = self.cash - self.capital
        return profit

    def run(self):
        self.download_data()
        self.calculate_indicators()
        self.apply_strategy()
        profit = self.evaluate_performance()

        print(f"\nTrading Summary for {self.symbol}")
        print("\n")
        for trade in self.trades:
            print(trade)

        print("\nFinal Capital:", round(self.cash, 2))
        print("Profit / Loss:", round(profit, 2))


strategy = TradingStrategy("MSFT", "2019-01-01", "2024-01-01")
strategy.run()
