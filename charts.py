import plotly.graph_objects as go

def create_price_chart(data, user_input, selected_period, currency_display):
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
    
    return fig

def create_volume_chart(data, user_input, selected_period):
    fig = go.Figure()
    
    fig.add_trace(
        go.Bar(
            x = data.index,
            y = data["Volume"],
            name = "Trading Volume",
        )
    )
    
    fig.update_layout(
                title = f"{user_input} Trading Volume - {selected_period}",
                xaxis_title = "Date",
                yaxis_title = "Shares Traded"
    )
    return fig