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