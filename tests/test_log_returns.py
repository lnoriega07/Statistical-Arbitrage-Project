import numpy as np
import pandas as pd
import pytest
from src.returns import log_returns

def make_good_prices():
    idx = pd.date_range(start="2023-01-02", periods=3, freq='B')
    prices = pd.DataFrame({"AAPL": [150, 155, 160], "MSFT": [300, 305, 310]}, index=idx)
    return prices

def test_zero_rets_is_caught():
    idx = pd.date_range(start="2023-01-02", periods=3, freq='B')
    prices = pd.DataFrame({"AAPL": [150, 150, 150], "MSFT": [300, 300, 300]}, index=idx)

    log_rets = log_returns(prices)
    assert np.allclose(log_rets.values[1:], 0), "Log returns should be zero for constant prices"

def test_doubling_prices():
    idx = pd.date_range(start="2023-01-02", periods=3, freq='B')
    prices = pd.DataFrame({"AAPL": [150, 300, 600], "MSFT": [300, 600, 1200]}, index=idx)

    log_rets = log_returns(prices)

    assert np.allclose(log_rets.values, np.log(2)), "Log returns should be log(2) for doubling prices"