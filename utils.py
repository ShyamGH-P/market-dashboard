def format_price(price, currency):
    if currency == "GBp":
        return f"{price:.2f}p"
    currency_symbols = {
        "USD" : "$",
        "GBP" : "£",
        "EUR" : "€",
        }
    currency_symbol = currency_symbols.get(currency, currency + " ")
    return f"{currency_symbol}{price:.2f}"