import pandas as pd
from . import data_loader as dl

def calculate_daily_returns(close_prices: pd.Series) -> pd.Series:
    """Calculate daily returns

    Daily returns are calculated based on close prices.

    Args:
        close_prices: Series of closing prices 

    Returns:
        Series with historical daily price returns.
    """
    return close_prices.pct_change().dropna()

def calculate_cagr(close_prices: pd.Series) -> float:
    """Calculate CAGR (Compound Annual Growth Rate)

    CAGR is calculated based on close prices

    Args:
        close_prices: Series of closing prices 

    Returns:
        float, which shows CAGR
    """
    day_difference = (close_prices.index[-1] - close_prices.index[0])
    year_count = day_difference.days / 365.25
    return pow(close_prices.iloc[-1] / close_prices.iloc[0], 1 / year_count) - 1

def calculate_max_drawdown(close_prices: pd.Series) -> float:
    """Calculate Max Drawdown

    Max Drawdown is calculated based on close prices

    Args:
        close_prices: Series of closing prices 

    Returns:
        float, which shows max drawdown
    """
    running_max = close_prices.cummax()
    max_drawdowns = (close_prices - running_max) / running_max
    return max_drawdowns.min()

if __name__ == "__main__":
    data = dl.get_price_data("SPY")

    print(f"daily returns: {calculate_daily_returns(data['Close'])}")
    print(f"CAGR: {calculate_cagr(data['Close'])}")
    print(f"Max Drawdown: {calculate_max_drawdown(data['Close'])}")