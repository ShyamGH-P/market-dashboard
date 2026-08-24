import streamlit as st
from utils import format_price
from analytics import calculate_metrics, normalise_prices, calculate_period_return
from charts import create_volume_chart, create_price_chart, create_comparison_chart
from data import get_stock_data

st.title("Financial Market Analytics Dashboard")
st.write("Analyse key stock metrics across different time periods " \
"of your choice, explore underlying market data and compare the performance of two stocks.")

user_input = st.text_input("Please enter a stock ticker (e.g. AAPL):").strip().upper()
period_options = {
"1 Month": "1mo",
"3 Months": "3mo", 
"6 Months": "6mo", 
"1 Year": "1y"}
selected_period = st.selectbox("Please select a time range", period_options.keys(), index=3)
time_range = period_options[selected_period]

comparison_ticker = st.text_input("Compare against (optional):", "").strip().upper()


if user_input:
    data, currency, error = get_stock_data(user_input, time_range)

    if error == "retrieval_error":
        st.error("Check the ticker symbol and your connection, then try again.")

    elif error == "invalid_ticker":
        st.error(f"No data found for {user_input}. Please enter a valid stock ticker.")

    else:
        currency_display = "pence" if currency == "GBp" else currency

        data["MA20"] = data["Close"].rolling(window=20).mean() 
        data["MA50"] = data["Close"].rolling(window=50).mean()
        data["Daily Return"] = data["Close"].pct_change()

        metrics = calculate_metrics(data)

        latest_close = metrics["latest_close"]
        period_high = metrics["period_high"]
        period_low = metrics["period_low"]
        period_return = metrics["period_return"]
        annualised_volatility = metrics["annualised_volatility"]
        average_volume = metrics["average_volume"]
        latest_volume = metrics["latest_volume"]
        volume_ratio = metrics["volume_ratio"]
        
        latest_close_display = format_price(latest_close, currency)
        period_high_display = format_price(period_high, currency)
        period_low_display = format_price(period_low, currency)
        
        col1, col2, col3, col4, col5 = st.columns(5)
        col1.metric("Latest close", latest_close_display)
        col2.metric(f"{selected_period} high", period_high_display)
        col3.metric(f"{selected_period} low", period_low_display)
        col4.metric(f"{selected_period} return", f"{period_return:.2f}%")
        col5.metric("Annualised volatility", f"{annualised_volatility * 100:.2f}%",
        help="Annualised estimate of the variability in daily returns. Higher values indicate greater price variability.")

        fig = create_price_chart(data, user_input, selected_period, currency_display)

        st.plotly_chart(fig, use_container_width=True)

        if comparison_ticker:
            data2, _, error2 = get_stock_data(comparison_ticker, time_range)

            if error2 == "retrieval_error":
                st.error("Check the ticker symbol and your connection, then try again.")

            elif error2 == "invalid_ticker":
                st.error(f"No data found for {comparison_ticker}. Please enter a valid stock ticker.")

            else:
                st.subheader(f"Performance Comparison between {user_input} and {comparison_ticker}")

                primary_return = calculate_period_return(data)
                comparison_return = calculate_period_return(data2)

                return_difference = primary_return - comparison_return

                if round(primary_return, 2) > round(comparison_return, 2):
                    outperformer = user_input
                elif round(comparison_return, 2) > round(primary_return, 2):
                    outperformer = comparison_ticker
                else:
                    outperformer = None

                col9,col10,col11 = st.columns(3)

                col9.metric(f"{user_input} Return", f"{primary_return:.2f}%")
                col10.metric(f"{comparison_ticker} Return", f"{comparison_return:.2f}%")

                if outperformer is None:
                    col11.metric("Outperformance", "Tie")
                else:
                    col11.metric("Outperformance", f"{outperformer} +{abs(return_difference):.2f}pp")

                normalised_primary = normalise_prices(data)
                normalised_comparison = normalise_prices(data2)
        
                comparison_fig = create_comparison_chart(data.index, data2.index, normalised_primary, normalised_comparison,
                                                user_input, comparison_ticker, selected_period)
                st.plotly_chart(comparison_fig, use_container_width=True)
            

        st.subheader("Trading Activity")

        col6, col7, col8 = st.columns(3)

        col6.metric("Latest Volume",f"{latest_volume/1_000_000:.2f}M")
        col7.metric("Average Daily Volume",f"{average_volume/1_000_000:.2f}M")
        col8.metric("Relative Volume",f"{volume_ratio:.2f}x",
        help="Relative volume compares the latest trading volume with the average daily trading volume over the selected period. " \
        "Above 1.0x indicates higher-than-average volume, while below 1.0x indicates lower-than-average volume.")

        fig2 = create_volume_chart(data, user_input, selected_period)

        st.plotly_chart(fig2, use_container_width=True)

        with st.expander("View The Raw Market Data"):
            st.dataframe(data)
