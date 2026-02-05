**Trading Strategy — README**

This repository contains a simple moving-average crossover trading strategy implemented in `tradingstrategy.py` using `yfinance` for historical data.

**Prerequisites**
- **Python:** 3.8 or newer
- **Packages:** `yfinance`, `pandas`, `numpy`

**Setup**
1. (Optional) Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install --upgrade pip
pip install yfinance pandas numpy
```

**Run**
- The strategy is implemented in [tradingstrategy.py](tradingstrategy.py). By default the script instantiates the `TradingStrategy` at the bottom of the file, for example:

- `strategy = TradingStrategy("AAPL", "2018-01-01", "2023-12-31")`

- To run with the default settings:

```bash
python tradingstrategy.py
```

**Change symbol or dates**
To test a different ticker or date range, edit the instantiation line in [tradingstrategy.py](tradingstrategy.py). Example replacement:

`strategy = TradingStrategy("MSFT", "2019-01-01", "2024-01-01")`

Save and re-run `python tradingstrategy.py`.

**What the script does (brief)**
- Downloads historical data for the requested symbol and date range.
- Cleans the data by dropping duplicate indices and forward-filling NaN values.
- Computes 50-day and 200-day moving averages.
- Buys when a golden cross occurs (MA50 crosses above MA200) using up to $5,000 capital.
- Sells when the golden cross reverses or forces a sell on the last available row.
- Prints each trade and final capital / profit.

**Notes & Troubleshooting**
- Ensure you have an active internet connection for `yfinance` to download data.
- If `yfinance` download fails, try a different ticker or a narrower date range.
- The script is single-position: it will not open a new position while one is already held.

**Suggested next steps**
- Add command-line arguments to `tradingstrategy.py` to pass symbol and dates without editing the file.
- Save trade logs to CSV for further analysis.
