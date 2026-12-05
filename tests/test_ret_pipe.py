import src.pipeline as pipeline
import pandas as pd
import pytest
import re

def test_save_and_load_round_trip(tmp_path, monkeypatch):
    # Create a temporary directory for processed data
    processed_dir = tmp_path / "processed"
    processed_dir.mkdir()

    # Monkeypatch the PROCESSED_DIR to point to the temporary directory
    monkeypatch.setattr(pipeline, "PROCESSED_DIR", processed_dir)

    # Create a sample log returns DataFrame
    log_rets = pd.DataFrame({"AAPL": [0.01, 0.02], "MSFT": [0.03, 0.04]}, index=pd.date_range("2023-01-01", periods=2, freq='B'))

    # Save the log returns to a parquet file
    filename = "log_returns.parquet"
    pipeline.save_log_returns(log_rets, filename)

    # Load the log returns from the parquet file
    loaded_log_rets = pipeline.load_log_returns(filename)

    # Assert that the saved and loaded DataFrames are equal
    pd.testing.assert_frame_equal(log_rets, loaded_log_rets, check_freq=False)

def test_missing_file_raises():

    filename = 'XXXXX'
    with pytest.raises(FileNotFoundError, match="Does not exist, run build_log_returns first"):
        pipeline.load_log_returns(filename)