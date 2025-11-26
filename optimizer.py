import numpy as np
import pandas as pd

def simulate_portfolios(returns, n_portfolios=10000):
    mean_returns = returns.mean() * 252
    cov_matrix = returns.cov() * 252
    tickers = returns.columns

    results = []
    weights_list = []

    for _ in range(n_portfolios):
        weights = np.random.random(len(tickers))
        weights /= weights.sum()

        port_return = np.dot(weights, mean_returns)
        port_vol = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))
        sharpe = port_return / port_vol

        results.append([port_return, port_vol, sharpe])
        weights_list.append(weights)

    df = pd.DataFrame(results, columns=["Return", "Volatility", "Sharpe"])
    return df, np.array(weights_list), tickers

