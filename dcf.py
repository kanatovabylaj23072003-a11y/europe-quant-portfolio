import yfinance as yf

def simple_dcf(ticker, growth=0.04, discount=0.10):
    """
    Очень грубая DCF-оценка на базе последнего Free Cash Flow.
    Если данных нет, возвращает None.
    """
    stock = yf.Ticker(ticker)
    cf = stock.cashflow

    if cf is None or cf.empty:
        return None

    if "Free Cash Flow" not in cf.index:
        return None

    fcf = float(cf.loc["Free Cash Flow"].iloc[0])

    intrinsic = fcf * (1 + growth) / (discount - growth)
    return intrinsic

