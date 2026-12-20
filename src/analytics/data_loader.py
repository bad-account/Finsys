#pathlib = modul for filesystem orientation
import pathlib 
import pandas as pd
import yfinance as yf

def get_price_data(ticker: str) -> pd.DataFrame:
    """Download historical price data for a ticker and save it as Parquet.

    If a cached Parquet file already exists in the data directory, it is
    loaded directly. Otherwise, data is fetched from Yahoo Finance, the
    MultiIndex ticker level is removed, and the result is cached.

    Args:
        ticker: Stock or ETF ticker symbol (e.g., "SPY").

    Returns:
        DataFrame with historical price data indexed by date.

    Raises:
        RuntimeError: If data cannot be downloaded or the result is empty.
    """

    # pathlib Path as overloaded / operator
    data_path = pathlib.Path(__file__).resolve().parent.parent / "data" 

    ticker_filepath = data_path / f"{ticker}.parquet"
    if ticker_filepath.exists():
        return pd.read_parquet(path=ticker_filepath)        

    ticker_data = yf.download(ticker, period="max", auto_adjust=True)

    if ticker_data is None or ticker_data.empty:
        raise RuntimeError(f"Function {get_price_data.__name__} ERROR\nUnable to download ticker data\n")

    '''
        Remove ticker symbol from coloumn name
        by default it uses multiindex, e.g. ('Close', 'SPY'), ('High', 'SPY'), ('Low', 'SPY'), ('Open', 'SPY'), ('Volume', 'SPY')
        we remove ticker (e.g. 'SPY'), so we get 'Close', 'High', 'Low', 'Open', 'Volume'
    '''

    if isinstance(ticker_data.columns, pd.MultiIndex): # we do this to tell pylance that we're working with multi index
        ticker_data.columns = ticker_data.columns.droplevel(['Ticker']) 

    data_path.mkdir(parents=True, exist_ok=True)
    ticker_data.to_parquet(ticker_filepath)

    return ticker_data
