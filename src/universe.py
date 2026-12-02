UNIVERSE = {
    "oil_exp": ["APA", "COP", "DVN", "EOG", "OXY"],
    "refiners": ["MPC", "PSX", "VLO"],
    "semis": ["ADI", "AVGO", "INTC", "MCHP", "MU", "NVDA", "QCOM", "TXN"],
    "banks": ["BAC", "C", "JPM", "PNC", "TFC", "USB", "WFC", "CFG", "FITB", "HBAN", "KEY", "MTB", "RF"],
    "elec_util": ["LNT", "AEP", "DUK", "EIX", "ETR", "ES", "FE", "PEG", "SO", "WEC"]
}

ALL_TICKERS = []
for group, tickers in UNIVERSE.items():
    ALL_TICKERS.extend(tickers)

TICKER_TO_GROUP = {t: group for group, tickers in UNIVERSE.items() for t in tickers}

assert len(ALL_TICKERS) == len(set(ALL_TICKERS)), "duplicate ticker in universe"