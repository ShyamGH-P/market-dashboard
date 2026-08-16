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
        currency = ticker.fast_info["currency"]
        currency_display = "pence" if currency == "GBp" else currency
        data["MA20"] = data["Close"].rolling(window=20).mean() 
        data["MA50"] = data["Close"].rolling(window=50).mean()

        if currency == "GBp":
            latest_close_display = f"{latest_close:.2f}p"
            year_high_display = f"{year_high:.2f}p"
            year_low_display = f"{year_low:.2f}p"

        else:
            currency_symbols = {
                "USD" : "$",
                "GBP" : "£",
                "EUR" : "€",
            }

            currency_symbol = currency_symbols.get(currency, currency + " ")

            latest_close_display = f"{currency_symbol}{latest_close:.2f}"
            year_high_display = f"{currency_symbol}{year_high:.2f}"
            year_low_display = f"{currency_symbol}{year_low:.2f}"

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Latest close", latest_close_display)
        col2.metric("One-year high", year_high_display)
        col3.metric("One-year low", year_low_display)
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

        fig.add_trace(
            go.Scatter(
                x=data.index,
                y=data["MA20"],
                mode="lines",
                name="20-Day Moving Average"
            )
        )

        fig.add_trace(
            go.Scatter(
                x=data.index,
                y=data["MA50"],
                mode="lines",
                name="50-Day Moving Average"
            )
        )

        fig.update_layout(
            title = f"{user_input} Closing Price - 1 Year",
            xaxis_title = "Date",
            yaxis_title = f"Price ({currency_display})"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(data)
    else:
        st.error(f"No data found for {user_input}. Please enter a valid stock ticker.")