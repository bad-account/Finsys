#pathlib = modul for filesystem orientation
import pathlib 
import pandas as pd
import yfinance as yf

def get_price_data(ticker):

    # pathlib Path as overloaded / operator
    data_path = pathlib.Path(__file__).resolve().parent.parent / "data" 

    ticker_filepath = data_path / f"{ticker}.parquet"
    if ticker_filepath.exists():
        return pd.read_parquet(path=ticker_filepath)        

    ticker_data = yf.download(ticker, period="max", auto_adjust=True)

    if ticker_data is None or ticker_data.empty:
        raise RuntimeError(f"Function {get_price_data.__name__} ERROR\nUnable to download ticker data\n")

    data_path.mkdir(parents=True, exist_ok=True)
    ticker_data.to_parquet(ticker_filepath)

    return ticker_data


