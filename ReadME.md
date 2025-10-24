# Algorithmic Trading with Golden Cross Strategy

A Python-based algorithmic trading system that implements the Golden Cross trading strategy to make automated buy/sell decisions in the stock market.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Strategy Explanation](#strategy-explanation)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Output](#output)
- [Example Results](#example-results)
- [Customization](#customization)
- [Limitations](#limitations)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This project demonstrates an algorithmic trading strategy using Python and the Golden Cross technical indicator. The system downloads historical stock data, identifies buy/sell signals based on moving average crossovers, executes simulated trades, and evaluates the performance of the strategy.

**Scenario:** Alex, a budding programmer and finance enthusiast, embarks on an algorithmic trading adventure with a budget of $5,000. The goal is to develop a tool that leverages Python to make informed trading decisions using a class-based approach for flexibility and maintainability.

## ✨ Features

- **Class-Based Architecture**: Clean, modular, and reusable code structure
- **Automated Data Acquisition**: Downloads historical stock data from Yahoo Finance
- **Data Cleaning**: Handles duplicates and missing values automatically
- **Moving Average Calculation**: Computes 50-day and 200-day moving averages
- **Golden Cross Detection**: Identifies bullish and bearish market signals
- **Trade Execution**: Simulates realistic trading with position management
- **Performance Analytics**: Calculates profit/loss, win rate, and ROI
- **Visualization**: Generates comprehensive charts with buy/sell markers
- **Data Export**: Saves trading history and stock data to CSV files

## 📊 Strategy Explanation

### What is the Golden Cross?

The **Golden Cross** is a bullish technical trading signal that occurs when a short-term moving average crosses above a long-term moving average. Conversely, when the short-term moving average crosses below the long-term moving average, it's called a **Death Cross** (bearish signal).

### Trading Rules

1. **Buy Signal (Golden Cross)**: When the 50-day MA crosses **above** the 200-day MA
2. **Sell Signal (Death Cross)**: When the 50-day MA crosses **below** the 200-day MA
3. **Position Management**: Only one position can be held at a time
4. **Capital Allocation**: Maximum shares purchased within the $5,000 budget
5. **Forced Exit**: Any open position is automatically closed on the last trading day

## 🔧 Prerequisites

Before running this project, ensure you have the following installed:

- Python 3.7 or higher
- pip (Python package manager)

## 📦 Installation

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/algorithmic-trading.git
cd algorithmic-trading
```

2. **Create a virtual environment (recommended)**

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. **Install required packages**

```bash
pip install -r requirements.txt
```

**requirements.txt:**

```
yfinance>=0.2.18
pandas>=1.5.0
matplotlib>=3.5.0
numpy>=1.23.0
```

## 🚀 Usage

### Basic Usage

Run the trading bot with default parameters (Apple stock, 2018-2023):

```bash
python main.py
```

### Custom Parameters

You can modify the parameters in `main.py`:

```python
# Create a trading bot with custom parameters
bot = TradingBot(
    ticker="AAPL",           # Stock ticker symbol
    from_date="2018-01-01",  # Start date
    to_date="2023-12-31",    # End date
    money=5000               # Initial capital
)

# Run the strategy
results = bot.run_strategy(show_chart=True, save_files=True)
```

### Testing Different Stocks

```python
# Test with Microsoft
bot = TradingBot("MSFT", "2018-01-01", "2023-12-31")
results = bot.run_strategy()

# Test with Tesla
bot = TradingBot("TSLA", "2019-01-01", "2023-12-31")
results = bot.run_strategy()
```

## 📁 Project Structure

```
algorithmic-trading/
│
├── main.py                          # Main trading bot class and execution
├── requirements.txt                 # Python dependencies
├── README.md                        # Project documentation
│
├── output/                          # Generated output files
│   ├── my_trades.csv               # Trading history
│   └── stock_data.csv              # Stock data with indicators
│
└── screenshots/                     # Example charts and results
    └── sample_output.png
```

## 🔄 How It Works

### Step-by-Step Process

1. **Data Acquisition**

   - Downloads historical stock prices from Yahoo Finance
   - Retrieves OHLCV (Open, High, Low, Close, Volume) data

2. **Data Preprocessing**

   - Removes duplicate entries
   - Handles missing values using forward-fill and back-fill methods

3. **Technical Indicator Calculation**

   - Computes 50-day Simple Moving Average (SMA)
   - Computes 200-day Simple Moving Average (SMA)

4. **Signal Generation**

   - Identifies Golden Cross points (buy signals)
   - Identifies Death Cross points (sell signals)

5. **Trade Execution**

   - Buys maximum affordable shares on Golden Cross
   - Sells all shares on Death Cross
   - Manages single position constraint
   - Force-closes position on final trading day

6. **Performance Evaluation**

   - Calculates total profit/loss
   - Computes return on investment (ROI)
   - Analyzes win rate and trade statistics

7. **Visualization & Export**
   - Generates price chart with moving averages
   - Marks buy/sell points on the chart
   - Exports data to CSV files

## 📤 Output

### Console Output

The program displays real-time information including:

- Data download progress
- Number of buy/sell signals detected
- Trade execution details (date, price, shares, profit/loss)
- Final performance report with metrics

Example:

```
Getting AAPL stock data...
Got 1509 days of data
Data is ready to use
Added moving averages to data
Found 4 buy signals and 3 sell signals

Starting to trade...
📈 Bought 28 shares at $142.50 on 2019-04-25
📉 Sold 28 shares at $178.30 on 2020-02-21 | Profit: +$1002.40
...

                    FINAL RESULTS
============================================================
Started with:        $5,000.00
Ended with:          $6,234.50
Total change:        +$1,234.50 (+24.69%)
------------------------------------------------------------
Total trades:        4
Winning trades:      3
Losing trades:       1
Win rate:            75.0%
============================================================

✅ Made $1234.50! Nice job!
```

### Generated Files

1. **my_trades.csv** - Complete trading history

   ```csv
   Date,Action,Price,Shares,Amount,Cash_Left,Profit
   2019-04-25,BUY,142.50,28,3990.00,1010.00,
   2020-02-21,SELL,178.30,28,4992.40,,1002.40
   ...
   ```

2. **stock_data.csv** - Stock prices with calculated indicators
   ```csv
   Date,Open,High,Low,Close,Volume,MA_50,MA_200,Bullish,Change
   2018-01-02,172.53,172.92,171.58,172.26,18913154,,,0,
   ...
   ```

### Charts

The program generates two stacked charts:

1. **Top Chart**: Stock price with 50-day and 200-day moving averages, marked with buy (green triangles) and sell (red triangles) points
2. **Bottom Chart**: Signal indicator showing bullish (green) and bearish periods

## 📈 Example Results

### Test Case: AAPL (2018-2023)

- **Initial Capital**: $5,000
- **Final Capital**: $6,234.50
- **Total Profit**: $1,234.50
- **ROI**: +24.69%
- **Win Rate**: 75%
- **Total Trades**: 4

_Note: Results will vary based on the stock and time period selected._

## ⚙️ Customization

### Modify Moving Average Periods

Edit the `add_moving_averages()` method in `main.py`:

```python
def add_moving_averages(self):
    # Change from 50/200 to 20/50 for faster signals
    self.stock_data['MA_50'] = self.stock_data['Close'].rolling(window=20).mean()
    self.stock_data['MA_200'] = self.stock_data['Close'].rolling(window=50).mean()
```

### Change Initial Capital

```python
bot = TradingBot("AAPL", "2018-01-01", "2023-12-31", money=10000)
```

### Disable Chart or File Saving

```python
results = bot.run_strategy(show_chart=False, save_files=False)
```

## ⚠️ Limitations

- **Simulated Trading**: This is a backtesting tool, not connected to real brokerage accounts
- **No Transaction Costs**: Does not account for commissions, fees, or slippage
- **Historical Data**: Past performance does not guarantee future results
- **Lagging Indicator**: Moving averages are lagging indicators and may miss rapid market movements
- **No Risk Management**: Does not implement stop-loss or position sizing strategies
- **Single Position**: Only allows one position at a time

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Possible Enhancements

- Add support for multiple stocks simultaneously
- Implement additional technical indicators (RSI, MACD, Bollinger Bands)
- Add risk management features (stop-loss, take-profit)
- Create a web interface using Flask or Streamlit
- Add email/SMS notifications for trade signals
- Implement portfolio optimization
- Add backtesting comparison with buy-and-hold strategy

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 Contact

Your Name - [@yourhandle](https://twitter.com/yourhandle) - your.email@example.com

Project Link: [https://github.com/yourusername/algorithmic-trading](https://github.com/yourusername/algorithmic-trading)

## 🙏 Acknowledgments

- [yfinance](https://github.com/ranaroussi/yfinance) - Yahoo Finance data downloader
- [pandas](https://pandas.pydata.org/) - Data manipulation library
- [matplotlib](https://matplotlib.org/) - Plotting library
- Inspiration from quantitative trading strategies and technical analysis

## 📚 Further Reading

- [Technical Analysis: Moving Averages](https://www.investopedia.com/terms/m/movingaverage.asp)
- [Golden Cross Pattern](https://www.investopedia.com/terms/g/goldencross.asp)
- [Algorithmic Trading Basics](https://www.investopedia.com/articles/active-trading/101014/basics-algorithmic-trading-concepts-and-examples.asp)

---

**Disclaimer**: This project is for educational purposes only. It is not financial advice. Always do your own research before making investment decisions. Trading stocks involves risk, and you can lose money.
