import yfinance as yf
import pandas as pd

# European large-cap tickers
TICKERS = ["BNP.PA", "INGA.AS", "DTE.DE", "NESN.SW", "SAN.MC"]
START_DATE = "2019-01-01"
END_DATE = "2025-11-01"

def download_data():
    print("Downloading price data...")
    df = yf.download(TICKERS, start=START_DATE, end=END_DATE)["Close"]
    df = df.dropna()
    return df

def get_returns():
    prices = download_data()
    returns = prices.pct_change().dropna()
    return returns


