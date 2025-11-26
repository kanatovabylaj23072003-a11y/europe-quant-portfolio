import matplotlib.pyplot as plt
import seaborn as sns

def plot_efficient_frontier(df, best_row):
    plt.figure(figsize=(10, 6))
    sc = plt.scatter(df["Volatility"], df["Return"], c=df["Sharpe"],
                     cmap="viridis", s=5)
    plt.colorbar(sc, label="Sharpe Ratio")
    plt.scatter(best_row["Volatility"], best_row["Return"],
                c="red", s=120, marker="*", label="Best Sharpe")
    plt.xlabel("Volatility")
    plt.ylabel("Expected Return")
    plt.legend()
    plt.title("Monte Carlo Efficient Frontier")
    plt.tight_layout()
    plt.savefig("results/efficient_frontier.png")
    plt.close()

def plot_correlation(returns):
    corr = returns.corr()
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True, cmap="Blues", fmt=".2f",
                xticklabels=returns.columns,
                yticklabels=returns.columns)
    plt.title("Asset Return Correlation Heatmap")
    plt.tight_layout()
    plt.savefig("results/correlation_heatmap.png")
    plt.close()

def plot_equity_curve(returns, weights):
    port_returns = (returns * weights).sum(axis=1)
    growth = (1 + port_returns).cumprod()

    plt.figure(figsize=(12, 6))
    plt.plot(growth.index, growth.values,
             label="Optimized Portfolio", linewidth=3)
    plt.xlabel("Date")
    plt.ylabel("Portfolio Value (Growth of 1)")
    plt.title("Best Portfolio Equity Curve")
    plt.legend()
    plt.tight_layout()
    plt.savefig("results/equity_curve.png")
    plt.close()

