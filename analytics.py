import math

def calculate_metrics(data):
    latest_close = data["Close"].iloc[-1]
    first_close = data["Close"].iloc[0]
    period_high = data["High"].max()
    period_low = data["Low"].min()
    period_return = calculate_period_return(data)

    daily_returns = data["Close"].pct_change()
    daily_volatility = daily_returns.std()
    annualised_volatility = daily_volatility * math.sqrt(252)

    valid_volume = data["Volume"].dropna()

    if not valid_volume.empty:
        average_volume = valid_volume.mean()
        latest_volume = valid_volume.iloc[-1]
        volume_ratio = latest_volume / average_volume
    else:
        average_volume = 0
        latest_volume = 0
        volume_ratio = 0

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

def normalise_prices(data):
    first_close = data["Close"].iloc[0]
    return ((data["Close"]/first_close) * 100)

def calculate_period_return(data):
    return (data["Close"].iloc[-1] - data["Close"].iloc[0]) / data["Close"].iloc[0] * 100
