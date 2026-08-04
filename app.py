import streamlit as st
import yfinance as yf
import pandas as pd

st.title("Financial Market Analytics Dashboard")
st.write("Market data and analysis will appear here.")

user_input = st.text_input("Please enter a stock ticker (e.g. AAPL):")

if user_input:
    ticker = yf.Ticker(user_input)
    data = ticker.history(period = "1y")

    st.dataframe(data)
