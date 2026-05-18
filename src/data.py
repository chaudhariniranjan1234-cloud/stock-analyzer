import yfinance as yf
import pandas as pd


def get_stock_data(ticker: str, period: str = "1y") -> pd.DataFrame:
    """
    Fetch historical stock data

    Parameters:
    ticker (str): Stock symbol (AAPL, TSLA, RELIANCE.NS)
    period (str): Time period (1y, 6mo, 5y)

    Returns:
    DataFrame: Stock data
    """

    try:
        stock = yf.Ticker(ticker)
        df = stock.history(period=period)

        if df.empty:
            raise ValueError("No data found. Check ticker.")

        return df

    except Exception as e:
        print(f"Error fetching data: {e}")
        return pd.DataFrame()