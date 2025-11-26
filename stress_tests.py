import numpy as np
from risk_metrics import portfolio_returns

def shock(returns, vec):
    out = returns.copy()
    for i, col in enumerate(returns.columns):
        out[col] = returns[col] * (1 + vec[i])
    return out

def run_stress_tests(returns, w):
    base = portfolio_returns(returns, w).mean() * 252

    shocks = {
        "Rate Hike": np.array([-0.25,-0.10,-0.15,-0.05,-0.20]),
        "Recession": np.array([-0.30,-0.30,-0.30,-0.20,-0.30]),
        "Energy Shock": np.array([-0.10,-0.05,-0.10,-0.02,-0.15])
    }

    results = {}
    for name, vec in shocks.items():
        rets = shock(returns, vec)
        ann = portfolio_returns(rets, w).mean() * 252
        results[name] = ann
    return results

