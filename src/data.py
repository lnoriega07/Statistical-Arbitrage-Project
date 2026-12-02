from pathlib import Path
import pandas as pd
import yfinance as yf

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

def download_prices(tickers, start, end, filename):
    """Download adjusted daily prices and volumes, caching to parquet"""
    path = RAW_DIR / filename

    if path.exists():
        print(f"Loading {filename} from cache")
        return pd.read_parquet(path)
    else:
        print(f"Downloading {filename} from Yahoo Finance")
        data = yf.download(tickers, start=start, end=end, auto_adjust=True)
        if data.empty:
            print(f"Warning: No data downloaded for {filename}")
            return pd.DataFrame()
        else:
            data.to_parquet(path)
            return data

def validate_data(data, expected_tickers):
    """Validate that prices DataFrame is clean"""
    prices = data["Close"]
    volume = data["Volume"]
    assert isinstance(prices, pd.DataFrame), "prices must be a DataFrame"
    assert isinstance(volume, pd.DataFrame), "volume must be a DataFrame"
    assert not prices.empty, "prices DataFrame is empty"
    assert not volume.empty, "volume DataFrame is empty"
    assert prices.index.is_monotonic_increasing, "prices index must be sorted"
    assert prices.index.is_unique, "prices index must be unique"
    assert isinstance(prices.index, pd.DatetimeIndex), "prices index must be a DatetimeIndex"
    assert isinstance(volume.index, pd.DatetimeIndex), "volume index must be a DatetimeIndex"
    assert set(prices.columns) == set(expected_tickers), "prices columns must match expected tickers"
    assert prices.isna().sum().sum() == 0, "prices DataFrame contains NaN values"
    assert (prices <= 0).sum().sum() == 0, "prices DataFrame contains non-positive values"
    assert (volume == 0).sum().sum() == 0, "volume DataFrame contains zero values"

