import yfinance as yf
import pandas as pd
from config import DCF_INPUTS, DCF_YEARS

def dcf_valuation(ticker):
    p = DCF_INPUTS[ticker]
    f = p["fcf0"]
    g = p["growth"]
    r = p["wacc"]
    tg = p["terminal_g"]

    cash = [(f * (1+g)**t) / ((1+r)**t) for t in range(1, DCF_YEARS+1)]
    terminal = cash[-1] * (1+tg) / (r - tg)
    terminal_pv = terminal / ((1+r)**DCF_YEARS)

    intrinsic = sum(cash) + terminal_pv
    price = yf.Ticker(ticker).history(period="1d")["Close"].iloc[-1]
    upside = intrinsic / price - 1

    return {"ticker": ticker, "intrinsic": intrinsic, "price": price, "upside": upside}

def run_dcf_for_all():
    return pd.DataFrame([dcf_valuation(t) for t in DCF_INPUTS])

