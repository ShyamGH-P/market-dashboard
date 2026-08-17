import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
import math

st.title("Financial Market Analytics Dashboard")
st.write("Market data and analysis will appear here.")

user_input = st.text_input("Please enter a stock ticker (e.g. AAPL):").strip().upper()
period_options = {
"1 Month": "1mo",
"3 Months": "3mo", 
"6 Months": "6mo", 
"1 Year": "1y"}
selected_period = st.selectbox("Please select a time range", period_options.keys(), index=3)
time_range = period_options[selected_period]

if user_input:
    ticker = yf.Ticker(user_input)
    data = ticker.history(period = time_range)

    if not data.empty:
        latest_close = data["Close"].iloc[-1]
        first_close = data["Close"].iloc[0]
        period_high = data["High"].max()
        period_low = data["Low"].min()
        period_return = (latest_close - first_close) / first_close * 100
        currency = ticker.fast_info["currency"]
        currency_display = "pence" if currency == "GBp" else currency
        data["MA20"] = data["Close"].rolling(window=20).mean() 
        data["MA50"] = data["Close"].rolling(window=50).mean()
        data["Daily Return"] = data["Close"].pct_change()
        daily_volatility = data["Daily Return"].std()
        annualised_volatility = daily_volatility * math.sqrt(252)
        average_volume = data["Volume"].mean()
        latest_volume = data["Volume"].iloc[-1]
        volume_ratio = latest_volume/average_volume

        if currency == "GBp":
            latest_close_display = f"{latest_close:.2f}p"
            period_high_display = f"{period_high:.2f}p"
            period_low_display = f"{period_low:.2f}p"

        else:
            currency_symbols = {
                "USD" : "$",
                "GBP" : "£",
                "EUR" : "€",
            }

            currency_symbol = currency_symbols.get(currency, currency + " ")

            latest_close_display = f"{currency_symbol}{latest_close:.2f}"
            period_high_display = f"{currency_symbol}{period_high:.2f}"
            period_low_display = f"{currency_symbol}{period_low:.2f}"

        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric("Latest close", latest_close_display)
        col2.metric(f"{selected_period} high", period_high_display)
        col3.metric(f"{selected_period} low", period_low_display)
        col4.metric(f"{selected_period} return", f"{period_return:.2f}%")
        col5.metric("Annualised volatility", f"{annualised_volatility*100:.2f}%")

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=data.index,
                y=data["Close"],
                mode="lines",
                name="Closing Price"
            )
        )

        if len(data) >= 20:
            fig.add_trace(
                go.Scatter(
                    x=data.index,
                    y=data["MA20"],
                    mode="lines",
                    name="20-Day Moving Average"
                )
            )

        if len(data) >= 50:
            fig.add_trace(
                go.Scatter(
                    x=data.index,
                    y=data["MA50"],
                    mode="lines",
                    name="50-Day Moving Average"
                )
            )

        fig.update_layout(
            title = f"{user_input} Closing Price - {selected_period}",
            xaxis_title = "Date",
            yaxis_title = f"Price ({currency_display})"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Trading Activity")

        col6, col7, col8 = st.columns(3)

        col6.metric("Latest Volume",f"{latest_volume/1000000:.2f}M")
        col7.metric("Average Daily Average",f"{average_volume/1000000:.2f}M")
        col8.metric("Relative Volume",f"{volume_ratio:.2f}x")

        fig2 = go.Figure()

        fig2.add_trace(
            go.Bar(
                x = data.index,
                y = data["Volume"],
                name = "Trading Volume",
            )
        )

        fig2.update_layout(
                    title = f"{user_input} Trading Volume - {selected_period}",
                    xaxis_title = "Date",
                    yaxis_title = "Shares Traded"
                )

        st.plotly_chart(fig2, use_container_width=True)

        st.dataframe(data)
    else:
        st.error(f"No data found for {user_input}. Please enter a valid stock ticker.")