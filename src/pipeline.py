from pathlib import Path
import pandas as pd
from src.returns import log_returns
from src.data import download_prices
from src.paths import PROCESSED_DIR

# PROCESSED_DIR = Path(__file__).resolve().parent.parent / "data" / "processed"

def save_log_returns(log_rets, filename):
    """Save log returns DataFrame to parquet"""
    path = PROCESSED_DIR / filename
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    log_rets.to_parquet(path)

def build_log_returns(tickers, start, end, prices_filename, log_rets_filename):
    """Download prices, calculate log returns, and save to parquet"""
    data = download_prices(tickers, start, end, prices_filename)
    prices = data["Close"]
    log_rets = log_returns(prices)
    save_log_returns(log_rets, log_rets_filename)
    return log_rets

def load_log_returns(filename):
    """Load log returns DataFrame from parquet"""
    path = PROCESSED_DIR / filename
    if not path.exists():
        raise FileNotFoundError("Does not exist, run build_log_returns first")
    log_rets = pd.read_parquet(path)
    return log_rets