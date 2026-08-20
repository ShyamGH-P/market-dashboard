import yfinance as yf

def get_stock_data(ticker_symbol, time_range):
    try:
        ticker = yf.Ticker(ticker_symbol)

        data = ticker.history(period = time_range)
        data = data.dropna(subset = ["Close"]).copy()

        if data.empty:
            return data, None, "invalid_ticker"

        currency = ticker.fast_info["currency"]

        return data, currency, None

    except Exception:
        return None, None, "retrieval_error"