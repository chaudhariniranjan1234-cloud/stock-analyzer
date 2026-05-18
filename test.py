from src.data import get_stock_data

df = get_stock_data("AAPL")
print(df.tail())