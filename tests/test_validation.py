import numpy as np
import pandas as pd
import pytest
from src.data import validate_data

TICKERS = ["AAPL", "MSFT"]

def make_good_data():
    # Create a valid DataFrame with no NaN or non-positive values
    idx = pd.date_range(start="2023-01-02", periods=3, freq='B')
    close = pd.DataFrame({"AAPL": [150, 155, 160], "MSFT": [300, 305, 310]}, index=idx)
    volume = pd.DataFrame({"AAPL": [1000000, 1200000, 1100000], "MSFT": [2000000, 2100000, 2200000]}, index=idx)
    return {"Close": close, "Volume": volume}

def test_nan_is_caught():
    # Create a DataFrame with NaN values
    data = make_good_data()
    data["Close"].iloc[1, 0] = np.nan  # Introduce NaN in AAPL prices

    with pytest.raises(ValueError, match="prices DataFrame contains NaN values"):
        validate_data(data, TICKERS)

def test_zero_price_is_caught():
    data = make_good_data()
    data["Close"].iloc[1, 0] = 0  # Introduce zero price in AAPL prices

    with pytest.raises(ValueError, match="prices DataFrame contains non-positive values"):
        validate_data(data, TICKERS)

def test_negative_price_is_caught():
    data = make_good_data()
    data["Close"].iloc[1, 0] = -10  # Introduce negative price in AAPL prices

    with pytest.raises(ValueError, match="prices DataFrame contains non-positive values"):
        validate_data(data, TICKERS)

def test_missing_ticker_is_caught():
    data = make_good_data()
    expected_tickers = ["AAPL", "MSFT", "GOOG"]  # Introduce a missing ticker in expected_tickers

    with pytest.raises(ValueError, match="prices columns must match expected tickers"):
        validate_data(data, expected_tickers)

def test_extra_ticker_is_caught():
    data = make_good_data()
    data["Close"]["GOOG"] = [1000, 1010, 1020]  # Introduce an extra ticker in prices DataFrame

    with pytest.raises(ValueError, match="prices columns must match expected tickers"):
        validate_data(data, TICKERS)

def test_empty_prices_is_caught():
    data = make_good_data()
    data["Close"] = pd.DataFrame()  # Make prices DataFrame empty

    with pytest.raises(ValueError, match="prices DataFrame is empty"):
        validate_data(data, TICKERS)

def test_empty_volume_is_caught():
    data = make_good_data()
    data["Volume"] = pd.DataFrame()  # Make volume DataFrame empty

    with pytest.raises(ValueError, match="volume DataFrame is empty"):
        validate_data(data, TICKERS)

def test_invalid_prices_index_is_caught():
    data = make_good_data()
    data["Close"].index = ["2023-01-02", "2023-01-03", "2023-01-04"]  # Change index to a list of strings
    with pytest.raises(TypeError, match="prices index must be a DatetimeIndex"):
        validate_data(data, TICKERS)

def test_non_monotonic_prices_index_is_caught():
    data = make_good_data()
    data["Close"] = data["Close"].sort_index(ascending=False)  # Reverse the index to make it non-monotonic

    with pytest.raises(ValueError, match="prices index must be sorted"):
        validate_data(data, TICKERS)

def test_duplicate_prices_index_is_caught():
    data = make_good_data()
    data["Close"] = data["Close"].iloc[[0, 0, 1, 2]]  # Duplicate the first index to create a non-unique index

    with pytest.raises(ValueError, match="prices index must be unique"):
        validate_data(data, TICKERS)

def test_invalid_volume_index_is_caught():
    data = make_good_data()
    data["Volume"].index = ["2023-01-02", "2023-01-03", "2023-01-04"]  # Change index to a list of strings
    with pytest.raises(TypeError, match="volume index must be a DatetimeIndex"):
        validate_data(data, TICKERS)

def test_non_monotonic_volume_index_is_caught():
    data = make_good_data()
    data["Volume"] = data["Volume"].sort_index(ascending=False)  # Reverse

    with pytest.raises(ValueError, match="volume index must be sorted"):
        validate_data(data, TICKERS)

def test_duplicate_volume_index_is_caught():
    data = make_good_data()
    data["Volume"] = data["Volume"].iloc[[0, 0, 1, 2]]  # Duplicate the first index to create a non-unique index

    with pytest.raises(ValueError, match="volume index must be unique"):
        validate_data(data, TICKERS)

def test_valid_data_passes():
    data = make_good_data()

    # This should not raise any exceptions
    validate_data(data, TICKERS)

