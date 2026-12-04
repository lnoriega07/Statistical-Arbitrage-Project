import numpy as np

def log_returns(prices):
    # calculates log returns for a prices DataFrame
    log_rets = np.log(prices / prices.shift(1))
    return log_rets.iloc[1:]
