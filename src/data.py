from pathlib import Path
from src.paths import RAW_DIR
import pandas as pd
import yfinance as yf

# RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

def download_prices(tickers, start, end, filename):
    """Download adjusted daily prices and volumes, caching to parquet"""
    path = RAW_DIR / filename

    if path.exists():
        print(f"Loading {filename} from cache")
        data = pd.read_parquet(path)
        validate_data(data, tickers)
        return data
    else:
        print(f"Downloading {filename} from Yahoo Finance")
        data = yf.download(tickers, start=start, end=end, auto_adjust=True)
        if data.empty:
            raise ValueError("Downloaded data is empty")
        else:
            validate_data(data, tickers)
            RAW_DIR.mkdir(parents=True, exist_ok=True)
            data.to_parquet(path)
            return data

def validate_data(data, expected_tickers):
    """Validate that prices DataFrame is clean"""
    prices = data["Close"]
    volume = data["Volume"]
    if not isinstance(prices, pd.DataFrame):
        raise TypeError("prices must be a DataFrame")
    if not isinstance(volume, pd.DataFrame):
        raise TypeError("volume must be a DataFrame")
    if prices.empty:
        raise ValueError("prices DataFrame is empty")
    if volume.empty:
        raise ValueError("volume DataFrame is empty")
    if not prices.index.is_monotonic_increasing:
        raise ValueError("prices index must be sorted")
    if not prices.index.is_unique:
        raise ValueError("prices index must be unique")
    if not isinstance(prices.index, pd.DatetimeIndex):
        raise TypeError("prices index must be a DatetimeIndex")
    if not isinstance(volume.index, pd.DatetimeIndex):
        raise TypeError("volume index must be a DatetimeIndex")
    if not volume.index.is_monotonic_increasing:
        raise ValueError("volume index must be sorted")
    if not volume.index.is_unique:
        raise ValueError("volume index must be unique")
    if not set(prices.columns) == set(expected_tickers):
        raise ValueError("prices columns must match expected tickers")
    if not prices.isna().sum().sum() == 0:
        raise ValueError("prices DataFrame contains NaN values")
    if not (prices <= 0).sum().sum() == 0:
        raise ValueError("prices DataFrame contains non-positive values")

