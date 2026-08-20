import yfinance as yf

def get_stock_data(ticker_symbol, time_range):
    ticker = yf.Ticker(ticker_symbol)

    data = ticker.history(period = time_range)
    data = data.dropna(subset = ["Close"]).copy()

    currency = ticker.fast_info["currency"]

    return data, currency