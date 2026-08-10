import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

st.title("Financial Market Analytics Dashboard")
st.write("Market data and analysis will appear here.")

user_input = st.text_input("Please enter a stock ticker (e.g. AAPL):").strip().upper()

if user_input:
    ticker = yf.Ticker(user_input)
    data = ticker.history(period = "1y")

    if not data.empty:
        latest_close = data["Close"].iloc[-1]
        first_close = data["Close"].iloc[0]
        year_high = data["High"].max()
        year_low = data["Low"].min()
        year_return = (latest_close - first_close) / first_close * 100

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Latest close", f"${latest_close:.2f}")
        col2.metric("One-year high", f"${year_high:.2f}")
        col3.metric("One-year low", f"${year_low:.2f}")
        col4.metric("One-year return", f"{year_return:.2f}%")

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=data.index,
                y=data["Close"],
                mode="lines",
                name="Closing Price"
            )
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(data)
    else:
        st.error(f"No data found for {user_input}. Please enter a valid stock ticker.")