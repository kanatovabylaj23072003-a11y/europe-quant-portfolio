from data_loader import get_returns, TICKERS
from optimizer import simulate_portfolios
from risk import calculate_var, calculate_cvar
from stress import rate_hike_shock, recession_shock, energy_shock
from dcf import simple_dcf
from plots import plot_efficient_frontier, plot_equity_curve, plot_correlation
from utils import save_txt


def main():
    # 1) Load data and compute returns
    returns = get_returns()

    # 2) Monte Carlo portfolio optimization
    df, weights_array, tickers = simulate_portfolios(returns)
    best_idx = df["Sharpe"].idxmax()
    best_row = df.loc[best_idx]
    best_weights = weights_array[best_idx]

    # 3) Plots
    plot_efficient_frontier(df, best_row)
    plot_correlation(returns)
    plot_equity_curve(returns, best_weights)

    # 4) Save portfolio weights and metrics
    weights_text = "\n".join(
        [f"{t}: {round(w, 3)}" for t, w in zip(tickers, best_weights)]
    )
    save_txt("portfolio_weights.txt", weights_text)

    metrics_text = f"""
Return (annual): {best_row['Return']:.4f}
Volatility (annual): {best_row['Volatility']:.4f}
Sharpe: {best_row['Sharpe']:.4f}
"""
    save_txt("metrics.txt", metrics_text)

    # 5) VaR / CVaR for optimized portfolio (on daily returns)
    daily_portfolio_returns = (returns * best_weights).sum(axis=1)
    var_95 = calculate_var(daily_portfolio_returns, level=0.95)
    cvar_95 = calculate_cvar(daily_portfolio_returns, level=0.95)

    var_text = f"""
VaR 95% (daily): {var_95:.5f}
CVaR 95% (daily): {cvar_95:.5f}
"""
    save_txt("var_cvar.txt", var_text)

    # 6) Simple stress tests
    stress_text = f"""
Rate Hike Shock (mean return * 0.92): {rate_hike_shock(daily_portfolio_returns):.5f}
Recession Shock (mean return * 0.85): {recession_shock(daily_portfolio_returns):.5f}
Energy Shock (mean return * 0.95): {energy_shock(daily_portfolio_returns):.5f}
"""
    save_txt("stress_test.txt", stress_text)

    # 7) Simple DCF per stock
    dcf_lines = []
    for t in TICKERS:
        intrinsic = simple_dcf(t)
        dcf_lines.append(f"{t}: {intrinsic}")
    save_txt("dcf_values.txt", "\n".join(dcf_lines))

    print("Done. Check 'results/' for PNG charts and 'output/' for TXT reports.")


if __name__ == "__main__":
    main()

