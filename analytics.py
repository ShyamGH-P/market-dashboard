import math

def calculate_metrics(data):
    latest_close = data["Close"].iloc[-1]
    first_close = data["Close"].iloc[0]
    period_high = data["High"].max()
    period_low = data["Low"].min()
    period_return = (latest_close - first_close) / first_close * 100

    daily_returns = data["Close"].pct_change()
    daily_volatility = daily_returns.std()
    annualised_volatility = daily_volatility * math.sqrt(252)

    average_volume = data["Volume"].mean()
    latest_volume = data["Volume"].iloc[-1]
    volume_ratio = latest_volume / average_volume

    return {
        "latest_close": latest_close,
        "period_high": period_high,
        "period_low": period_low,
        "period_return": period_return,
        "annualised_volatility": annualised_volatility,
        "average_volume": average_volume,
        "latest_volume": latest_volume,
        "volume_ratio": volume_ratio
    }