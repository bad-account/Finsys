import pandas as pd
from . import data_loader as dl

# WORK IN PROGRESS
def run_backtest(
        weights: dict[str, float],
        rebalance_frequency: str = "quaterly",
        initial_capital = 10000
) -> pd.Series:

    return pd.Series()