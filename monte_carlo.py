import numpy as np
import matplotlib.pyplot as plt
from config import RISK_FREE_RATE, N_PORTFOLIOS
from data_loader import get_returns

def simulate_efficient_frontier(returns):
    m = returns.mean() * 252
    c = returns.cov() * 252
    n = len(m)
    rows = []
    for _ in range(N_PORTFOLIOS):
        w = np.random.random(n)
        w /= w.sum()
        r = np.dot(w, m)
        v = np.sqrt(w @ c @ w)
        s = (r - RISK_FREE_RATE) / v
        rows.append({"Return": r, "Volatility": v, "Sharpe": s, "Weights": w})
    return rows

def plot_frontier(df):
    import pandas as pd
    df = pd.DataFrame(df)
    best = df.loc[df["Sharpe"].idxmax()]

    plt.figure(figsize=(10,6))
    sc = plt.scatter(df["Volatility"], df["Return"], c=df["Sharpe"], cmap="viridis", s=8)
    plt.colorbar(sc, label="Sharpe Ratio")
    plt.scatter(best["Volatility"], best["Return"], marker="*", s=250, c="red")
    plt.title("Monte Carlo Efficient Frontier")
    plt.xlabel("Volatility")
    plt.ylabel("Expected Return")
    plt.tight_layout()
    plt.savefig("efficient_frontier.png", dpi=300)
    return best

