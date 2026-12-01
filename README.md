Statistical Arbitrage Project

Goal: learn how a market-neutral pairs trading strategy works and how it is implemented
Status: In progress: Week 1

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
├── data/
│   ├── raw/          (.gitkeep inside)
│   └── processed/    (.gitkeep inside)
├── notebooks/
├── src/
│   └── __init__.py
└── tests/