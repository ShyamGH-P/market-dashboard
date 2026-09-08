# Financial Market Analytics Dashboard

Financial Market Analytics Dashboard simplifies the process of researching and analysing stocks, by bringing key market information into one interactive dashboard.

The application retrieves historical market data using the Python `yfinance` library and allows users to analyse metrics such as closing prices, returns, volatility, and trading volume across different time periods. Users can also compare the performance of two stocks to evaluate how they have performed relative to each other.

## Live Demo
[Launch the Financial Market Analytics Dashboard](https://financial-market-analytics.streamlit.app/)

## Features

- Analyse key stock metrics including latest close, period high and low, period return, and annualised volatility.
- Select between 1-month, 3-month, 6-month, and 1-year analysis periods.
- Visualise historical closing prices using interactive Plotly charts.
- Track 20-day and 50-day moving averages to identify short- and medium-term price trends.
- Analyse trading activity using volume charts and metrics including latest volume, average daily volume, and relative volume.
- Compare two stocks using normalised performance, allowing stocks with different prices and currencies to be compared on the same scale.
- Compare period returns and identify which stock outperformed and by how many percentage points.
- Inspect the underlying historical market data in a dataframe.
- Handle missing market data and invalid or unsuccessful ticker requests.

## Tech Stack

- **Python** — core programming language used to build the application and implement its financial analysis.
- **Streamlit** — builds the interactive web interface and displays metrics, charts, user inputs, and market data.
- **yfinance** — retrieves historical stock market data and ticker information from Yahoo Finance.
- **Plotly** — creates interactive price, volume, and stock comparison charts.
- **pandas** — cleans, organises, transforms, and analyses the market data.
- **Git / GitHub** — provides version control and tracks the development history of the project.

## Project Structure

```text
financial-market-analytics-dashboard/
│
├── app.py
├── data.py
├── analytics.py
├── charts.py
├── utils.py
├── requirements.txt
└── README.md
```

- `app.py` — coordinates the application by connecting the data, analytics, charting, and utility modules and displaying the results through the Streamlit interface.
- `data.py` — handles stock market data retrieval and cleaning before the data is used elsewhere in the application.
- `analytics.py` — performs financial calculations and analysis, including returns, volatility, volume metrics, and normalised performance.
- `charts.py` — creates the interactive Plotly visualisations for price, trading volume, and stock comparisons.
- `utils.py` — contains reusable helper functions, such as formatting stock prices according to their currency.

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Navigate into the project directory

```bash
cd <repository-name>
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

### 5. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit application

```bash
streamlit run app.py
```

The application should then open in your web browser.

## Analytical Methodology

### Period Return

Period return measures the percentage increase or decrease in a stock's closing price over the selected time period.

```text
Period Return = ((Final Close - Initial Close) / Initial Close) × 100
```

A positive value represents an increase in price, while a negative value represents a decrease.

### Annualised Volatility

Annualised volatility measures the variability of a stock's daily returns, expressed on an annualised basis.

Daily percentage returns are calculated first, followed by their standard deviation to determine daily volatility.

```text
Annualised Volatility = Daily Volatility × √252
```

The calculation uses approximately 252 trading days in a year. A higher percentage indicates greater variability in the stock's returns, while a lower percentage indicates more stable returns.

### Moving Averages

The dashboard calculates 20-day and 50-day moving averages using closing prices. At each point, the moving average represents the mean closing price across the previous 20 or 50 trading observations.

As each new trading day is added, the oldest observation leaves the calculation and the newest observation enters it. This smooths short-term price fluctuations and makes broader price trends easier to identify.

The 20-day moving average responds more quickly to recent price movements, while the 50-day moving average provides a smoother view of the longer-term trend.

### Normalised Performance Comparison

To compare stocks with different share prices on the same scale, the dashboard normalises each stock's starting closing price to 100.

Each subsequent closing price is measured relative to that starting value. For example, a normalised value of 110 represents a 10% increase from the starting price, while a value of 90 represents a 10% decrease.

This allows the relative performance of two stocks to be compared directly, regardless of differences in their actual share prices or currencies.

### Relative Volume

Relative volume compares the latest trading volume with the average daily trading volume over the selected period.

```text
Relative Volume = Latest Volume / Average Daily Volume
```

A relative volume of `1.0x` means the latest volume is equal to the period average. A value above `1.0x` indicates higher-than-average trading activity, while a value below `1.0x` indicates lower-than-average activity.

## Limitations and Future Improvements

- **Data source dependency** — Market data is retrieved using `yfinance`, meaning the dashboard depends on the availability and reliability of Yahoo Finance data. A future version could integrate additional data providers to improve reliability.

- **Not a real-time trading platform** — The dashboard analyses historical daily market data and is not designed for real-time or intraday trading. Future development could incorporate a real-time market data API.

- **No predictive modelling** — The dashboard analyses historical market performance but does not attempt to predict future stock prices. Predictive or forecasting models could be explored as a future extension.

- **Not financial advice** — The dashboard is intended as an analytical and educational tool. Its metrics should be used as a starting point for further research rather than as the sole basis for investment decisions.

- **Scope of analysis** — The current version focuses on price, returns, volatility, moving averages, trading volume, and relative stock performance. Additional financial indicators and company fundamentals could be incorporated in future versions.

## Screenshots

### Stock Analysis

The dashboard displays key market metrics alongside closing prices and 20-day and 50-day moving averages.

![Stock analysis dashboard](assets/stock-analysis.png)

### Stock Performance Comparison

Two stocks can be normalised to a common starting value of 100, allowing their relative performance to be compared regardless of their underlying share prices.

![Stock performance comparison](assets/performance-comparison.png)

## Disclaimer

This project is intended for educational and analytical purposes only. The information presented by the dashboard should not be considered financial or investment advice.
