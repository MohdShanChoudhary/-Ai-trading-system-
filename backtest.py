"""
Backtesting System - Test AI performance on historical data
See how much profit/loss the AI would have made
"""

import pandas as pd
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt
from ai_trading_system import InradayTradingAI

class TradingBacktest:
    """
    Backtest the AI trading system on historical data
    """
    
    def __init__(self, stock_symbol, initial_capital=100000):
        self.stock = stock_symbol
        self.initial_capital = initial_capital
        self.capital = initial_capital
        self.positions = []
        self.trades = []
        self.equity_curve = []
        
    def run_backtest(self, ai_system, confidence_threshold=60):
        """
        Run backtest on trained AI system
        confidence_threshold: Only take trades above this confidence level
        """
        print(f"\n{'='*70}")
        print(f"📊 BACKTESTING: {self.stock}")
        print(f"{'='*70}\n")
        print(f"💰 Initial Capital: ₹{self.initial_capital:,.2f}")
        print(f"🎯 Confidence Threshold: {confidence_threshold}%\n")
        
        df = ai_system.data.copy()
        df = df.dropna()
        
        # Get predictions for all data points
        X = df[ai_system.features]
        predictions = ai_system.model.predict(X)
        probabilities = ai_system.model.predict_proba(X)
        
        df['Prediction'] = predictions
        df['Confidence'] = probabilities.max(axis=1) * 100
        df['Predicted_Signal'] = df['Prediction'].apply(lambda x: 'BUY' if x == 1 else 'SELL')
        
        # Simulate trading
        position = None  # Current position: None, 'LONG', 'SHORT'
        entry_price = 0
        entry_time = None
        quantity = 0
        
        for idx, row in df.iterrows():
            # Skip if confidence is too low
            if row['Confidence'] < confidence_threshold:
                self.equity_curve.append({
                    'Time': idx,
                    'Equity': self.capital,
                    'Position': position or 'CASH'
                })
                continue
            
            current_price = row['Close']
            signal = row['Predicted_Signal']
            
            # Entry logic
            if position is None:
                if signal == 'BUY':
                    # Enter LONG position
                    quantity = int(self.capital * 0.95 / current_price)  # Use 95% of capital
                    entry_price = current_price
                    entry_time = idx
                    position = 'LONG'
                    
                    self.positions.append({
                        'Type': 'LONG',
                        'Entry_Time': entry_time,
                        'Entry_Price': entry_price,
                        'Quantity': quantity,
                        'Confidence': row['Confidence']
                    })
            
            # Exit logic (simple: exit at opposite signal)
            elif position == 'LONG':
                if signal == 'SELL' or idx == df.index[-1]:  # Exit on SELL or last candle
                    # Exit LONG position
                    exit_price = current_price
                    pnl = (exit_price - entry_price) * quantity
                    pnl_pct = (exit_price - entry_price) / entry_price * 100
                    
                    self.capital += pnl
                    
                    trade = {
                        'Entry_Time': entry_time,
                        'Exit_Time': idx,
                        'Type': 'LONG',
                        'Entry_Price': entry_price,
                        'Exit_Price': exit_price,
                        'Quantity': quantity,
                        'PnL': pnl,
                        'PnL_Pct': pnl_pct,
                        'Duration': (idx - entry_time).total_seconds() / 60,  # minutes
                        'Confidence': row['Confidence']
                    }
                    self.trades.append(trade)
                    
                    position = None
                    quantity = 0
            
            # Record equity
            if position == 'LONG':
                unrealized_pnl = (current_price - entry_price) * quantity
                current_equity = self.capital + unrealized_pnl
            else:
                current_equity = self.capital
            
            self.equity_curve.append({
                'Time': idx,
                'Equity': current_equity,
                'Position': position or 'CASH'
            })
        
        # Calculate metrics
        self.calculate_metrics()
    
    def calculate_metrics(self):
        """
        Calculate performance metrics
        """
        if not self.trades:
            print("❌ No trades executed!")
            return
        
        trades_df = pd.DataFrame(self.trades)
        
        # Basic metrics
        total_trades = len(trades_df)
        winning_trades = len(trades_df[trades_df['PnL'] > 0])
        losing_trades = len(trades_df[trades_df['PnL'] < 0])
        win_rate = winning_trades / total_trades * 100
        
        total_profit = trades_df[trades_df['PnL'] > 0]['PnL'].sum()
        total_loss = abs(trades_df[trades_df['PnL'] < 0]['PnL'].sum())
        net_profit = trades_df['PnL'].sum()
        
        profit_factor = total_profit / total_loss if total_loss > 0 else float('inf')
        
        avg_win = trades_df[trades_df['PnL'] > 0]['PnL'].mean() if winning_trades > 0 else 0
        avg_loss = trades_df[trades_df['PnL'] < 0]['PnL'].mean() if losing_trades > 0 else 0
        
        roi = (self.capital - self.initial_capital) / self.initial_capital * 100
        
        # Max drawdown
        equity_df = pd.DataFrame(self.equity_curve)
        equity_df['Peak'] = equity_df['Equity'].cummax()
        equity_df['Drawdown'] = (equity_df['Equity'] - equity_df['Peak']) / equity_df['Peak'] * 100
        max_drawdown = equity_df['Drawdown'].min()
        
        # Display results
        print(f"\n{'='*70}")
        print(f"📈 BACKTEST RESULTS")
        print(f"{'='*70}\n")
        
        print(f"💰 PROFIT & LOSS:")
        print(f"   Initial Capital:     ₹{self.initial_capital:,.2f}")
        print(f"   Final Capital:       ₹{self.capital:,.2f}")
        print(f"   Net Profit/Loss:     ₹{net_profit:,.2f}")
        print(f"   ROI:                 {roi:.2f}%")
        print(f"   Max Drawdown:        {max_drawdown:.2f}%\n")
        
        print(f"📊 TRADE STATISTICS:")
        print(f"   Total Trades:        {total_trades}")
        print(f"   Winning Trades:      {winning_trades}")
        print(f"   Losing Trades:       {losing_trades}")
        print(f"   Win Rate:            {win_rate:.2f}%\n")
        
        print(f"💵 PROFIT METRICS:")
        print(f"   Total Profit:        ₹{total_profit:,.2f}")
        print(f"   Total Loss:          ₹{total_loss:,.2f}")
        print(f"   Profit Factor:       {profit_factor:.2f}")
        print(f"   Avg Win:             ₹{avg_win:,.2f}")
        print(f"   Avg Loss:            ₹{avg_loss:,.2f}\n")
        
        # Best and worst trades
        best_trade = trades_df.loc[trades_df['PnL'].idxmax()]
        worst_trade = trades_df.loc[trades_df['PnL'].idxmin()]
        
        print(f"🌟 BEST TRADE:")
        print(f"   Date: {best_trade['Entry_Time']}")
        print(f"   Profit: ₹{best_trade['PnL']:,.2f} ({best_trade['PnL_Pct']:.2f}%)\n")
        
        print(f"💔 WORST TRADE:")
        print(f"   Date: {worst_trade['Entry_Time']}")
        print(f"   Loss: ₹{worst_trade['PnL']:,.2f} ({worst_trade['PnL_Pct']:.2f}%)\n")
        
        return {
            'Total_Trades': total_trades,
            'Win_Rate': win_rate,
            'Net_Profit': net_profit,
            'ROI': roi,
            'Profit_Factor': profit_factor,
            'Max_Drawdown': max_drawdown
        }
    
    def plot_equity_curve(self):
        """
        Plot equity curve over time
        """
        if not self.equity_curve:
            print("No equity data to plot!")
            return
        
        equity_df = pd.DataFrame(self.equity_curve)
        
        plt.figure(figsize=(14, 7))
        
        # Plot equity curve
        plt.subplot(2, 1, 1)
        plt.plot(equity_df['Time'], equity_df['Equity'], linewidth=2, color='blue')
        plt.axhline(y=self.initial_capital, color='red', linestyle='--', label='Initial Capital')
        plt.title(f'{self.stock} - Equity Curve', fontsize=14, fontweight='bold')
        plt.xlabel('Time')
        plt.ylabel('Portfolio Value (₹)')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        # Plot drawdown
        plt.subplot(2, 1, 2)
        equity_df['Peak'] = equity_df['Equity'].cummax()
        equity_df['Drawdown'] = (equity_df['Equity'] - equity_df['Peak']) / equity_df['Peak'] * 100
        plt.fill_between(equity_df['Time'], equity_df['Drawdown'], 0, alpha=0.3, color='red')
        plt.plot(equity_df['Time'], equity_df['Drawdown'], color='darkred', linewidth=1)
        plt.title('Drawdown %', fontsize=12, fontweight='bold')
        plt.xlabel('Time')
        plt.ylabel('Drawdown (%)')
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(f'{self.stock}_backtest.png', dpi=150)
        print(f"📊 Chart saved as {self.stock}_backtest.png")
        plt.close()
    
    def save_trades_report(self):
        """
        Save detailed trades to CSV
        """
        if not self.trades:
            return
        
        trades_df = pd.DataFrame(self.trades)
        filename = f'{self.stock}_trades_report.csv'
        trades_df.to_csv(filename, index=False)
        print(f"💾 Trades report saved to {filename}")


def run_comprehensive_backtest(stock, capital=100000):
    """
    Run complete backtest with all analysis
    """
    # Initialize and train AI
    print(f"🤖 Training AI for {stock}...")
    ai = InradayTradingAI(stock)
    
    if not ai.fetch_historical_data(period='6mo', interval='5m'):
        return
    
    ai.calculate_technical_indicators()
    ai.train_model()
    
    # Run backtest
    backtest = TradingBacktest(stock, initial_capital=capital)
    backtest.run_backtest(ai, confidence_threshold=65)
    
    # Generate reports
    backtest.plot_equity_curve()
    backtest.save_trades_report()
    
    print(f"\n{'='*70}")
    print("✅ Backtest Complete!")
    print(f"{'='*70}\n")
    
    return backtest


if __name__ == "__main__":
    print("📊 AI Trading System - Backtesting Module")
    print("=" * 70)
    
    stock = input("\nEnter stock symbol (e.g., RELIANCE): ").strip().upper()
    capital = input("Enter initial capital (default 100000): ").strip()
    capital = int(capital) if capital else 100000
    
    backtest = run_comprehensive_backtest(stock, capital)
