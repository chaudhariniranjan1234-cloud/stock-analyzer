import streamlit as st
from src.data import get_stock_data
from src.indicators import add_indicators
from src.signals import generate_signal
from src.portfolio import calculate_portfolio
import plotly.graph_objects as go

st.set_page_config(page_title="Stock Analyzer Pro", layout="wide")
st.title("📊 Stock Analyzer Pro")

st.sidebar.header("User Input")

ticker = st.sidebar.text_input("Enter Stock Ticker", "AAPL")
investment = st.sidebar.number_input("Investment Amount (₹)", value=10000)

df = get_stock_data(ticker)

if df.empty:
    st.error("❌ Invalid ticker or no data found")
else:
    df = add_indicators(df)

    fig = go.Figure()

    fig.add_trace(go.Candlestick(
        x=df.index,
        open=df['Open'],
        high=df['High'],
        low=df['Low'],
        close=df['Close'],
        name="Price"
    ))

    fig.add_trace(go.Scatter(x=df.index, y=df["BB_high"], name="BB High"))
    fig.add_trace(go.Scatter(x=df.index, y=df["BB_low"], name="BB Low"))

    st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("RSI")
        st.line_chart(df["RSI"])

    with col2:
        st.subheader("MACD")
        st.line_chart(df[["MACD", "MACD_signal"]])

    signal = generate_signal(df)

    if signal == "BUY":
        st.success("📈 BUY SIGNAL")
    elif signal == "SELL":
        st.error("📉 SELL SIGNAL")
    else:
        st.warning("⚖️ HOLD")

    final_value = calculate_portfolio(df, investment)

    st.subheader("📊 Portfolio Simulation")
    st.write(f"Final Value: ₹{final_value}")

    if st.checkbox("Show Raw Data"):
        st.write(df.tail())