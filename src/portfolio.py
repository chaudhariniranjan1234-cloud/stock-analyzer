import pandas as pd

def calculate_portfolio(df, investment=10000):
    # Calculate daily returns
    returns = df["Close"].pct_change()

    # Calculate cumulative returns (compounding)
    cumulative = (1 + returns).cumprod()

    # Final portfolio value
    final_value = investment * cumulative.iloc[-1]

    return round(final_value, 2)