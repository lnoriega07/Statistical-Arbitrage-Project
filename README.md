Statistical Arbitrage Project

Goal: learn how a market-neutral pairs trading strategy works and how it is implemented
Status: In progress: Week 2

Setup Instructions:
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

Folder Structure:
stat-arb/
├── README.md
├── LOG.md
├── .gitignore
├── requirements.txt
├── Stocks.md
├── pyproject.toml
├── data/
│   ├── raw/          (.gitkeep inside)
│   └── processed/    (.gitkeep inside)
├── notebooks/
|   ├── 01_explore_data.ipynb
|   └── 02_stationarity.ipynb
├── reports/
|   └── figures/   
├── src/
│   ├── __init__.py
|   ├── data.py
|   ├── experiments.py
|   ├── paths.py
|   ├── pipeline.py
|   ├── plots.py
|   ├── returns.py
|   └── universe.py
└── tests/
    ├── test_log_returns.py
    ├── test_ret_pipe.py
    └── test_validation.py