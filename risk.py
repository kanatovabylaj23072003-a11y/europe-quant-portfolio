import numpy as np

def calculate_var(returns, level=0.95):
    var = np.percentile(returns, (1 - level) * 100)
    return var

def calculate_cvar(returns, level=0.95):
    var = calculate_var(returns, level)
    cvar = returns[returns < var].mean()
    return cvar

