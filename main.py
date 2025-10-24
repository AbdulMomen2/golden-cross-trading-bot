import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt


class GoldenCrossTrader:
    
    def __init__(self, symbol, start_date, end_date, initial_capital=5000):

        self.symbol = symbol
        self.start_date = start_date
        self.end_date = end_date
        self.initial_capital = initial_capital
        self.capital = initial_capital
        
        self.data = None
        self.trades = []
        self.shares_held = 0
        self.in_position = False
        
    def download_data(self):
        # Download historical stock data
        self.data = yf.download(self.symbol, start=self.start_date, end=self.end_date, progress=False)
        print(f"Downloaded {len(self.data)} rows of data")
        
    def clean_data(self):
        # Remove duplicates
        initial_rows = len(self.data)
        self.data = self.data[~self.data.duplicated()]
        duplicates_removed = initial_rows - len(self.data)
        
        # Forward fill and backward fill NaN values
        self.data = self.data.ffill()
        
        if duplicates_removed > 0:
            print(f"Removed {duplicates_removed} duplicate rows")
        print(" Data cleaned")
        
    def calculate_moving_averages(self):
        """Calculate 50-day and 200-day moving averages."""
        self.data['MA_50'] = self.data['Close'].rolling(window=50).mean()
        self.data['MA_200'] = self.data['Close'].rolling(window=200).mean()
        print("Moving averages calculated")
        
    def generate_signals(self):
        # Create signal column: 1 when MA_50 > MA_200 (bullish), 0 otherwise
        self.data['Signal'] = 0
        self.data.loc[self.data['MA_50'] > self.data['MA_200'], 'Signal'] = 1
        
        # Detect signal changes (crossovers)
        self.data['Signal_Change'] = self.data['Signal'].diff()
        
        # Count golden crosses and death crosses
        golden_crosses = (self.data['Signal_Change'] == 1).sum()
        death_crosses = (self.data['Signal_Change'] == -1).sum()
        
        print(f"✅ Signals generated: {golden_crosses} Golden Crosses, {death_crosses} Death Crosses")
        
    def execute_trades(self):       
        # Get buy signals (Golden Cross) and sell signals (Death Cross)
        buy_signals = self.data[self.data['Signal_Change'] == 1]
        sell_signals = self.data[self.data['Signal_Change'] == -1]
        
        # Combine and sort all signals chronologically
        all_signals = pd.concat([
            buy_signals[['Close', 'Signal_Change']],
            sell_signals[['Close', 'Signal_Change']]
        ]).sort_index()
        
        # Process each signal
        for date, row in all_signals.iterrows():
            price = float(row['Close'])
            signal_change = float(row['Signal_Change'])
            
            # BUY Signal (Golden Cross)
            if signal_change == 1 and not self.in_position:
                shares_to_buy = int(self.capital // price)
                if shares_to_buy > 0:
                    cost = shares_to_buy * price
                    self.capital -= cost
                    self.shares_held = shares_to_buy
                    self.in_position = True
                    
                    self.trades.append({
                        'Date': date,
                        'Action': 'BUY',
                        'Price': price,
                        'Shares': shares_to_buy,
                        'Amount': cost,
                        'Capital': self.capital
                    })
                    
                    print(f"📈 BUY  | {date.date()} | ${price:.2f} | {shares_to_buy} shares")
            
            # SELL Signal (Death Cross)
            elif signal_change == -1 and self.in_position:
                sell_value = self.shares_held * price
                buy_price = self.trades[-1]['Price']
                profit = sell_value - (self.shares_held * buy_price)
                
                self.capital += sell_value
                
                self.trades.append({
                    'Date': date,
                    'Action': 'SELL',
                    'Price': price,
                    'Shares': self.shares_held,
                    'Amount': sell_value,
                    'Profit': profit,
                    'Capital': self.capital
                })
                
                print(f"📉 SELL | {date.date()} | ${price:.2f} | {self.shares_held} shares | P/L: ${profit:+.2f}")
                
                self.shares_held = 0
                self.in_position = False
        
        # Force close position if still open on last day
        if self.in_position and self.shares_held > 0:
            last_date = self.data.index[-1]
            last_price = float(self.data.iloc[-1]['Close'])
            sell_value = self.shares_held * last_price
            buy_price = self.trades[-1]['Price']
            profit = sell_value - (self.shares_held * buy_price)
            
            self.capital += sell_value
            
            self.trades.append({
                'Date': last_date,
                'Action': 'FORCE CLOSE',
                'Price': last_price,
                'Shares': self.shares_held,
                'Amount': sell_value,
                'Profit': profit,
                'Capital': self.capital
            })
            
            print(f"⚠️  FORCE CLOSE | {last_date.date()} | ${last_price:.2f} | P/L: ${profit:+.2f}")
            
            self.shares_held = 0
            self.in_position = False
        
        print(f"\n✅ Executed {len(self.trades)} transactions")
    
    def calculate_performance(self):
        """Calculate and display trading performance metrics."""
        trades_df = pd.DataFrame(self.trades)
        
        # Calculate key metrics
        total_profit = self.capital - self.initial_capital
        return_percentage = (total_profit / self.initial_capital) * 100
        
        # Count trade statistics
        sell_trades = trades_df[trades_df['Action'].isin(['SELL', 'FORCE CLOSE'])]
        if not sell_trades.empty:
            profitable_trades = (sell_trades['Profit'] > 0).sum()
            losing_trades = (sell_trades['Profit'] < 0).sum()
            win_rate = (profitable_trades / len(sell_trades)) * 100
        else:
            profitable_trades = losing_trades = 0
            win_rate = 0
        
        # Display performance report
        print("\n" + "="*70)
        print(" " * 20 + "📈 FINAL PERFORMANCE REPORT 📈")
        print("="*70)
        print(f"\n{'Metric':<30} {'Value':>20}")
        print("-" * 70)
        print(f"{'Initial Capital':<30} {'$' + f'{self.initial_capital:,.2f}':>20}")
        print(f"{'Final Capital':<30} {'$' + f'{self.capital:,.2f}':>20}")
        print(f"{'Total Profit/Loss':<30} {'$' + f'{total_profit:+,.2f}':>20}")
        print(f"{'Return Percentage':<30} {f'{return_percentage:+.2f}%':>20}")
        print("-" * 70)
        print(f"{'Total Trades':<30} {len(sell_trades):>20}")
        print(f"{'Profitable Trades':<30} {profitable_trades:>20}")
        print(f"{'Losing Trades':<30} {losing_trades:>20}")
        if len(sell_trades) > 0:
            print(f"{'Win Rate':<30} {f'{win_rate:.2f}%':>20}")
        print("="*70)
        
        # Final verdict
        if total_profit > 0:
            print(f"\n✅ SUCCESS! Strategy made ${total_profit:.2f} profit ({return_percentage:+.2f}%)")
        elif total_profit < 0:
            print(f"\n❌ LOSS! Strategy lost ${abs(total_profit):.2f} ({return_percentage:.2f}%)")
        else:
            print(f"\n➖ BREAK EVEN! No profit or loss")
        print("="*70 + "\n")
        
        return trades_df
    
    def visualize(self):
        """Create visualization of trading strategy with buy/sell markers."""
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(15, 10), gridspec_kw={'height_ratios': [3, 1]})
        
        # Top plot: Price and Moving Averages
        ax1.plot(self.data.index, self.data['Close'], label='Close Price', 
                color='blue', linewidth=1.5, alpha=0.7)
        ax1.plot(self.data.index, self.data['MA_50'], label='50-Day MA', 
                color='orange', linewidth=2)
        ax1.plot(self.data.index, self.data['MA_200'], label='200-Day MA', 
                color='red', linewidth=2)
        
        # Mark buy and sell points
        buy_trades = [t for t in self.trades if t['Action'] == 'BUY']
        sell_trades = [t for t in self.trades if t['Action'] in ['SELL', 'FORCE CLOSE']]
        
        if buy_trades:
            buy_dates = [t['Date'] for t in buy_trades]
            buy_prices = [t['Price'] for t in buy_trades]
            ax1.scatter(buy_dates, buy_prices, color='green', marker='^', 
                       s=200, label='BUY', zorder=5, edgecolors='black', linewidths=2)
        
        if sell_trades:
            sell_dates = [t['Date'] for t in sell_trades]
            sell_prices = [t['Price'] for t in sell_trades]
            ax1.scatter(sell_dates, sell_prices, color='red', marker='v', 
                       s=200, label='SELL', zorder=5, edgecolors='black', linewidths=2)
        
        ax1.set_title(f'{self.symbol} Trading Strategy - Golden Cross', 
                     fontsize=16, fontweight='bold')
        ax1.set_ylabel('Price ($)', fontsize=12)
        ax1.legend(loc='upper left', fontsize=10)
        ax1.grid(True, alpha=0.3)
        
        # Bottom plot: Signals
        ax2.fill_between(self.data.index, 0, self.data['Signal'], 
                        alpha=0.3, color='green', label='Bullish Signal')
        ax2.set_xlabel('Date', fontsize=12)
        ax2.set_ylabel('Signal', fontsize=12)
        ax2.set_yticks([0, 1])
        ax2.set_yticklabels(['Bearish', 'Bullish'])
        ax2.legend(loc='upper left', fontsize=10)
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
        
        print("✅ Visualization complete")
    
    def save_results(self, trades_filename='trading_results.csv', 
                    data_filename='stock_data_with_indicators.csv'):
        """Save trading results and data to CSV files."""
        trades_df = pd.DataFrame(self.trades)
        trades_df.to_csv(trades_filename, index=False)
        self.data.to_csv(data_filename)
        print(f"✅ Results saved to '{trades_filename}' and '{data_filename}'")
    
    def run(self, visualize=True, save_results=True):

        # Execute strategy steps
        self.download_data()
        self.clean_data()
        self.calculate_moving_averages()
        self.generate_signals()
        self.execute_trades()
        
        # Calculate and display performance
        trades_df = self.calculate_performance()
        
        # Optional: Visualize results
        if visualize:
            self.visualize()
        
        # Optional: Save results
        if save_results:
            self.save_results()
        
        return trades_df


# Example usage
if __name__ == "__main__":
    # Initialize and run the trading strategy
    trader = GoldenCrossTrader("AAPL", "2018-01-01", "2023-12-31")
    results = trader.run()