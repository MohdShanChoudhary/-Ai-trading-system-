# 🚀 AI-Powered Intraday Trading System - Complete Guide

## 📋 Table of Contents
1. [What This System Does](#what-this-system-does)
2. [Installation](#installation)
3. [Quick Start](#quick-start)
4. [Detailed Usage](#detailed-usage)
5. [Understanding the Signals](#understanding-the-signals)
6. [Best Practices](#best-practices)
7. [Troubleshooting](#troubleshooting)

---

## 🎯 What This System Does

Your AI Trading System learns from historical data and provides:

✅ **Pattern Recognition**: Identifies profitable candlestick patterns
✅ **Volume Analysis**: Detects unusual buying/selling pressure
✅ **Time-based Insights**: Learns best trading times
✅ **Gap Analysis**: Predicts post-gap movements
✅ **Live Signals**: BUY/SELL signals with confidence levels
✅ **Risk Management**: Stop loss and target suggestions
✅ **Backtesting**: Test strategy on historical data

### What the AI Learns:

1. **Kis time par log zyada khareedte hain** (9:15-10:00, 3:00-3:30)
2. **Kis pattern ke baad price badhta hai** (Hammer, Bullish Engulfing, etc.)
3. **Gap up/down ke baad kya hota hai**
4. **Volume ke saath price movement**
5. **Support/Resistance levels**

---

## 💻 Installation

### Step 1: Install Python
Download Python 3.8+ from python.org

### Step 2: Install Required Libraries

```bash
# Open terminal/command prompt and run:

pip install yfinance pandas numpy scikit-learn matplotlib seaborn joblib

# Optional (for better technical indicators):
pip install ta-lib
```

### Step 3: Download the Files

Save these files in a folder:
- `ai_trading_system.py`
- `live_dashboard.py`
- `backtest.py`

---

## 🚀 Quick Start

### Option 1: Analyze Single Stock

```python
python ai_trading_system.py
```

It will:
1. Download data for RELIANCE (default)
2. Train AI model
3. Give current BUY/SELL signal

### Option 2: Live Dashboard (Multiple Stocks)

```python
python live_dashboard.py
```

Choose:
1. **Quick Scan** - Top 10 stocks
2. **Monitor Portfolio** - Your specific stocks
3. **Full Nifty 50** - All 50 stocks

### Option 3: Backtest Strategy

```python
python backtest.py
```

Enter stock name and capital to see:
- How much profit AI would have made
- Win rate
- Best/worst trades

---

## 📊 Detailed Usage

### 1. Training the AI on a Stock

```python
from ai_trading_system import InradayTradingAI

# Create AI system
ai = InradayTradingAI('TCS')

# Download 6 months of 5-minute candles
ai.fetch_historical_data(period='6mo', interval='5m')

# Calculate indicators
ai.calculate_technical_indicators()

# Train model
ai.train_model()

# Get signal
signal = ai.get_live_signal()
print(f"Signal: {signal['Signal']}")
print(f"Confidence: {signal['Confidence']:.1f}%")

# Save model for future use
ai.save_model('TCS_model.pkl')
```

### 2. Using Pre-trained Model

```python
# Load saved model
ai = InradayTradingAI('TCS')
ai.load_model('TCS_model.pkl')

# Still need fresh data for signals
ai.fetch_historical_data(period='1mo', interval='5m')
ai.calculate_technical_indicators()

# Get signal
signal = ai.get_live_signal()
```

### 3. Monitoring Multiple Stocks

```python
from live_dashboard import LiveTradingDashboard

# Your watchlist
stocks = ['RELIANCE', 'TCS', 'INFY', 'HDFC', 'ICICIBANK']

# Create dashboard
dashboard = LiveTradingDashboard(stocks)

# Train/load models
dashboard.initialize_models()

# Get current signals
dashboard.scan_all_stocks()

# Monitor continuously (refreshes every 5 min)
dashboard.monitor_continuously(interval_minutes=5)
```

### 4. Backtesting

```python
from backtest import TradingBacktest
from ai_trading_system import InradayTradingAI

# Train AI
ai = InradayTradingAI('RELIANCE')
ai.fetch_historical_data(period='6mo', interval='5m')
ai.calculate_technical_indicators()
ai.train_model()

# Run backtest with 1 lakh capital
backtest = TradingBacktest('RELIANCE', initial_capital=100000)
backtest.run_backtest(ai, confidence_threshold=65)

# See results
backtest.plot_equity_curve()  # Creates chart
backtest.save_trades_report()  # Saves CSV
```

---

## 🎯 Understanding the Signals

### Signal Output Example:

```
🎯 CURRENT SIGNAL:
   Action: BUY
   Confidence: 78.5%
   Probability Up: 78.5%
   Probability Down: 21.5%
```

### What This Means:

| Confidence | Action |
|-----------|--------|
| **70-100%** | Strong signal - Consider trading |
| **60-70%** | Moderate signal - Trade with caution |
| **Below 60%** | Weak signal - Skip or wait |

### Trading Rules:

1. **Only trade signals above 65% confidence**
2. **BUY Signal**:
   - Entry: Current market price
   - Target: 0.5-1% gain
   - Stop Loss: 0.3-0.5% below entry
   
3. **SELL Signal**:
   - Don't have position? Don't take short positions (risky)
   - Have position? Consider booking profit

4. **Best Trading Times**:
   - 9:15-10:00 AM (Opening volatility)
   - 2:30-3:30 PM (Closing momentum)

---

## 📈 Key Features Explained

### 1. Pattern Recognition
AI detects:
- Hammer, Doji, Engulfing patterns
- Shooting Star, Morning Star
- Consecutive bullish/bearish candles

### 2. Volume Analysis
```
High Volume + Price Up = Strong BUY
High Volume + Price Down = Strong SELL
Low Volume = Weak signal, skip
```

### 3. Gap Analysis
```
Gap Up > 1% + BUY signal = Momentum continuation
Gap Down > 1% + SELL signal = Further fall likely
```

### 4. Time-Based Learning
AI learns:
- 9:15-9:30: Opening range breakout
- 10:00-11:00: Post-opening consolidation
- 3:00-3:30: Closing rally/sell-off

### 5. Technical Indicators Used
- Moving Averages (SMA 5, 10, 20)
- RSI (Relative Strength Index)
- MACD (Moving Average Convergence Divergence)
- Bollinger Bands
- Volume Ratio

---

## ⚠️ Best Practices

### DO's ✅
1. **Trade only high-confidence signals (>65%)**
2. **Use stop loss ALWAYS** (0.3-0.5% below entry)
3. **Start with paper trading** (practice without real money)
4. **Keep position size small** (max 5% of capital per trade)
5. **Trade liquid stocks** (Nifty 50 only)
6. **Backtest before live trading** (see historical performance)
7. **Exit before 3:20 PM** (avoid last-minute volatility)

### DON'Ts ❌
1. **Don't trade all signals** (only best ones)
2. **Don't ignore stop loss**
3. **Don't overtrade** (max 2-3 trades per day)
4. **Don't trade low-confidence signals (<60%)**
5. **Don't trade during news events** (Budget, RBI policy)
6. **Don't risk more than 1% per trade**
7. **Don't use entire capital** (keep 20% as buffer)

### Risk Management
```python
Capital: ₹1,00,000
Risk per trade: 1% = ₹1,000
Position size: Calculate based on stop loss

Example:
Entry: ₹100
Stop Loss: ₹99.5 (0.5% = ₹0.50)
Max loss: ₹1,000
Quantity: 1,000 / 0.50 = 2,000 shares
Investment: 2,000 × ₹100 = ₹2,00,000

If capital < investment, reduce quantity!
```

---

## 🔧 Troubleshooting

### Problem 1: "No data found"
**Solution**: 
- Check internet connection
- Verify stock symbol (use NSE symbols)
- Try different period: `period='1mo'` instead of `6mo`

### Problem 2: "Model accuracy too low"
**Solution**:
- Increase data period: `period='1y'`
- Use 15min candles: `interval='15m'`
- More data = better learning

### Problem 3: "All signals are SELL" or "All signals are BUY"
**Solution**:
- Market is strongly trending
- Reduce confidence threshold to 55%
- Or wait for market to stabilize

### Problem 4: "Too many trades, all losing"
**Solution**:
- Increase confidence threshold to 70%+
- Add risk management rules
- Reduce position size

### Problem 5: Installation errors
**Solution**:
```bash
# Try this:
pip install --upgrade pip
pip install yfinance pandas numpy scikit-learn matplotlib seaborn joblib --upgrade

# If still fails, create virtual environment:
python -m venv trading_env
source trading_env/bin/activate  # On Windows: trading_env\Scripts\activate
pip install yfinance pandas numpy scikit-learn matplotlib seaborn joblib
```

---

## 📊 Sample Workflow

### Daily Trading Routine:

**9:00 AM**
```python
python live_dashboard.py
# Choose option 1: Quick Scan
# Review BUY signals with >70% confidence
```

**9:15 AM**
```python
# Market opens
# Check top 3 recommendations
# Enter positions with stop loss
```

**11:00 AM**
```python
# Run scan again
# Monitor existing positions
# Book partial profits if target hit
```

**3:00 PM**
```python
# Final scan
# Exit all positions before 3:20 PM
# Review day's performance
```

**After Market**
```python
# Run backtest on today's trades
# Update models with new data
# Plan for next day
```

---

## 🎓 Advanced Tips

### 1. Combine Multiple Timeframes
```python
# 5-min for entry/exit
ai_5m = InradayTradingAI('TCS')
ai_5m.fetch_historical_data(interval='5m')

# 15-min for trend confirmation
ai_15m = InradayTradingAI('TCS')
ai_15m.fetch_historical_data(interval='15m')

# Trade only if both agree
signal_5m = ai_5m.get_live_signal()
signal_15m = ai_15m.get_live_signal()

if signal_5m['Signal'] == signal_15m['Signal'] == 'BUY':
    print("Strong BUY - Both timeframes agree!")
```

### 2. Custom Features
Add your own indicators in `calculate_technical_indicators()`:
```python
# Add ATR (Average True Range)
df['TR'] = df['High'] - df['Low']
df['ATR'] = df['TR'].rolling(window=14).mean()

# Add to features list
self.features.append('ATR')
```

### 3. Multiple Models
Train separate models for:
- Morning session (9:15-12:00)
- Afternoon session (12:00-3:30)
- Gap up days
- Gap down days

---

## 📞 Support & Updates

### Getting Help:
1. Check this README first
2. Review code comments
3. Test with paper trading
4. Start small with real money

### Improving the System:
- Add more technical indicators
- Try different ML algorithms (XGBoost, LSTM)
- Optimize confidence thresholds
- Create stock-specific models

---

## ⚖️ Disclaimer

**IMPORTANT**: 
- This is an educational tool
- Past performance ≠ Future results
- Stock market involves risk
- Only invest what you can afford to lose
- Not financial advice - do your own research
- Author not responsible for trading losses

---

## 📈 Happy Trading! 

Start with paper trading, learn the system, and gradually move to real trading.

**Remember**: 
> "The goal is not to predict the future, but to manage risk and capture opportunities."

Good luck! 🚀
