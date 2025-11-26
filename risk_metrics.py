import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from data_loader import get_returns

def portfolio_returns(returns, w):
    return (returns @ w).dropna()

def compute_var_cvar(port_rets, alpha=0.95):
    arr = np.sort(port_rets)
    idx = int((1 - alpha) * len(arr))
    var = arr[idx]
    cvar = arr[:idx+1].mean()
    return var, cvar

def plot_correlation(returns):
    corr = returns.corr()
    plt.figure(figsize=(6,5))
    sns.heatmap(corr, annot=True, cmap="Blues")
    plt.title("Correlation Matrix")
    plt.tight_layout()
    plt.savefig("correlation_heatmap.png", dpi=300)

def plot_equity(returns, w):
    pr = portfolio_returns(returns, w)
    val = (1 + pr).cumprod()

    plt.figure(figsize=(10,5))
    for col in returns.columns:
        plt.plot((1 + returns[col]).cumprod(), alpha=0.5, label=col)
    plt.plot(val, label="Optimized", linewidth=3, color="black")
    plt.title("Best Portfolio Equity Curve")
    plt.legend()
    plt.tight_layout()
    plt.savefig("equity_curve.png", dpi=300)

    return pr

