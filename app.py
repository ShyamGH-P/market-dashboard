import streamlit as st
import yfinance as yf

st.title("Financial Market Analytics Dashboard")
st.write("Market data and analysis will appear here.")

user_input = st.text_input("Please enter a stock ticker (e.g. AAPL):").strip().upper()

if user_input:
    ticker = yf.Ticker(user_input)
    data = ticker.history(period = "1y")

    if not data.empty:
        st.dataframe(data)
    else:
        st.error(f"No data found for {user_input}. Please enter a valid stock ticker.")