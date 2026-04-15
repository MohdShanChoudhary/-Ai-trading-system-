"""
Live Trading Dashboard - Real-time signals for multiple stocks
Monitors Nifty 50 stocks and gives BUY/SELL alerts
"""

import pandas as pd
import time
from datetime import datetime
from ai_trading_system import InradayTradingAI, NIFTY_50_STOCKS
import os

class LiveTradingDashboard:
    """
    Real-time monitoring and signal generation for multiple stocks
    """
    
    def __init__(self, stocks_to_monitor):
        self.stocks = stocks_to_monitor
        self.ai_systems = {}
        self.signals_history = []
        
    def initialize_models(self):
        """
        Load or train models for all stocks
        """
        print("🔄 Initializing AI models for stocks...")
        
        for stock in self.stocks:
            print(f"\n📊 Setting up {stock}...")
            
            ai = InradayTradingAI(stock)
            
            # Check if pre-trained model exists
            model_file = f'{stock}_model.pkl'
            
            if os.path.exists(model_file):
                print(f"   Loading existing model...")
                ai.load_model(model_file)
                # Still need to fetch data for live signals
                ai.fetch_historical_data(period='1mo', interval='5m')
                ai.calculate_technical_indicators()
            else:
                print(f"   Training new model...")
                if ai.fetch_historical_data(period='3mo', interval='5m'):
                    ai.calculate_technical_indicators()
                    ai.train_model()
                    ai.save_model(model_file)
                else:
                    print(f"   ⚠️ Skipping {stock} - data unavailable")
                    continue
            
            self.ai_systems[stock] = ai
        
        print(f"\n✅ {len(self.ai_systems)} stocks ready for monitoring")
    
    def scan_all_stocks(self):
        """
        Scan all stocks and get current signals
        """
        signals = []
        
        print(f"\n{'='*80}")
        print(f"🔍 MARKET SCAN - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*80}\n")
        
        for stock, ai in self.ai_systems.items():
            try:
                signal = ai.get_live_signal()
                
                if signal:
                    signals.append({
                        'Stock': stock,
                        'Signal': signal['Signal'],
                        'Confidence': signal['Confidence'],
                        'Prob_Up': signal['Probability_Up'],
                        'Prob_Down': signal['Probability_Down'],
                        'Time': signal['Timestamp'].strftime('%H:%M:%S')
                    })
            except Exception as e:
                print(f"⚠️ Error scanning {stock}: {e}")
        
        # Create DataFrame for better display
        df = pd.DataFrame(signals)
        
        if not df.empty:
            # Sort by confidence
            df = df.sort_values('Confidence', ascending=False)
            
            # Separate BUY and SELL signals
            buy_signals = df[df['Signal'] == 'BUY']
            sell_signals = df[df['Signal'] == 'SELL']
            
            # Display BUY signals
            if not buy_signals.empty:
                print("🟢 BUY SIGNALS (High Confidence First):")
                print("-" * 80)
                for idx, row in buy_signals.iterrows():
                    print(f"  {row['Stock']:15} | Confidence: {row['Confidence']:5.1f}% | "
                          f"Up: {row['Prob_Up']:5.1f}% | Time: {row['Time']}")
                print()
            
            # Display SELL signals
            if not sell_signals.empty:
                print("🔴 SELL SIGNALS (High Confidence First):")
                print("-" * 80)
                for idx, row in sell_signals.iterrows():
                    print(f"  {row['Stock']:15} | Confidence: {row['Confidence']:5.1f}% | "
                          f"Down: {row['Prob_Down']:5.1f}% | Time: {row['Time']}")
                print()
            
            # Top recommendations
            top_buy = buy_signals.head(3)
            if not top_buy.empty:
                print("⭐ TOP 3 BUY RECOMMENDATIONS:")
                for idx, row in top_buy.iterrows():
                    print(f"   {idx+1}. {row['Stock']} - {row['Confidence']:.1f}% confidence")
                print()
        
        return df
    
    def monitor_continuously(self, interval_minutes=5):
        """
        Continuously monitor and update signals
        interval_minutes: How often to refresh signals
        """
        print(f"🔄 Starting continuous monitoring (refresh every {interval_minutes} min)")
        print("Press Ctrl+C to stop\n")
        
        try:
            while True:
                # Scan all stocks
                signals = self.scan_all_stocks()
                
                # Save to history
                if not signals.empty:
                    signals['Scan_Time'] = datetime.now()
                    self.signals_history.append(signals)
                
                # Wait before next scan
                print(f"\n⏳ Next scan in {interval_minutes} minutes...")
                print("=" * 80)
                time.sleep(interval_minutes * 60)
                
        except KeyboardInterrupt:
            print("\n\n🛑 Monitoring stopped by user")
            self.save_history()
    
    def save_history(self):
        """Save all signals to CSV for analysis"""
        if self.signals_history:
            all_signals = pd.concat(self.signals_history, ignore_index=True)
            filename = f"signals_history_{datetime.now().strftime('%Y%m%d')}.csv"
            all_signals.to_csv(filename, index=False)
            print(f"💾 Signals history saved to {filename}")


def quick_scan(top_n=10):
    """
    Quick scan of top Nifty 50 stocks
    """
    # Select top liquid stocks for quick scan
    top_stocks = NIFTY_50_STOCKS[:top_n]
    
    dashboard = LiveTradingDashboard(top_stocks)
    dashboard.initialize_models()
    signals = dashboard.scan_all_stocks()
    
    return signals


def monitor_portfolio(stocks_list):
    """
    Monitor specific stocks in your portfolio
    """
    dashboard = LiveTradingDashboard(stocks_list)
    dashboard.initialize_models()
    dashboard.monitor_continuously(interval_minutes=5)


def full_nifty50_scan():
    """
    Scan all Nifty 50 stocks
    """
    dashboard = LiveTradingDashboard(NIFTY_50_STOCKS)
    dashboard.initialize_models()
    dashboard.monitor_continuously(interval_minutes=10)


if __name__ == "__main__":
    print("🎯 Live Trading Dashboard")
    print("=" * 80)
    print("\nChoose mode:")
    print("1. Quick Scan (Top 10 stocks)")
    print("2. Monitor My Portfolio")
    print("3. Full Nifty 50 Scan")
    print("4. Single Stock Deep Analysis")
    
    choice = input("\nEnter choice (1-4): ").strip()
    
    if choice == '1':
        print("\n🚀 Starting Quick Scan...")
        quick_scan(top_n=10)
    
    elif choice == '2':
        print("\nEnter stock symbols separated by comma")
        print("Example: RELIANCE,TCS,INFY")
        stocks_input = input("Your stocks: ").strip().upper()
        stocks = [s.strip() for s in stocks_input.split(',')]
        monitor_portfolio(stocks)
    
    elif choice == '3':
        print("\n🚀 Starting Full Nifty 50 Scan...")
        full_nifty50_scan()
    
    elif choice == '4':
        stock = input("\nEnter stock symbol (e.g., RELIANCE): ").strip().upper()
        from ai_trading_system import analyze_stock
        analyze_stock(stock, train=True)
    
    else:
        print("Invalid choice!")
