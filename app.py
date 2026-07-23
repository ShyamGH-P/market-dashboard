import streamlit as st

st.title("Financial Market Analytics Dashboard")
st.write("Market data and analysis will appear here.")

user_input = st.text_input("Please enter a stock ticker (e.g. AAPL):")

if user_input:
    st.write("You entered:", user_input)