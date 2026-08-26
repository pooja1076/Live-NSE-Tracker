# Live NSE Stock Tracker

A Python-based tool that fetches real-time NSE stock data and generates trading signals.

### What it does
- Fetches live prices for RELIANCE, NIFTY, and other NSE stocks using yfinance API
- Calculates moving averages
- Gives BUY / SELL / HOLD signals based on strategy

### Tech Stack
- Python
- yfinance API
- Pandas

### How to Run
```bash
pip3 install yfinance pandas
python tracker.py
