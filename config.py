"""
Configuration File - Customize Your Trading Settings
Edit these values to control AI behavior
"""

# ==================== GENERAL SETTINGS ====================

# Initial capital for trading/backtesting (in Rupees)
INITIAL_CAPITAL = 100000

# Confidence threshold (only trade signals above this %)
CONFIDENCE_THRESHOLD = 65  # Recommended: 60-75

# Maximum percentage of capital to use per trade
POSITION_SIZE_PCT = 0.95  # 0.95 = 95% of capital

# ==================== DATA SETTINGS ====================

# Historical data period for training
# Options: '1mo', '3mo', '6mo', '1y', '2y'
DATA_PERIOD = '6mo'  # More data = better learning, but slower

# Candle interval
# Options: '1m', '5m', '15m', '30m', '1h'
CANDLE_INTERVAL = '5m'  # 5-min recommended for intraday

# ==================== RISK MANAGEMENT ====================

# Stop loss percentage (below entry price)
STOP_LOSS_PCT = 0.5  # 0.5% stop loss

# Target profit percentage (above entry price)
TARGET_PROFIT_PCT = 1.0  # 1% target

# Maximum trades per day
MAX_TRADES_PER_DAY = 3

# Maximum loss per day (trading stops if reached)
MAX_DAILY_LOSS = 2000  # Rupees

# Risk per trade (% of capital)
RISK_PER_TRADE_PCT = 1.0  # 1% risk

# ==================== TRADING HOURS ====================

# Market opening time
MARKET_OPEN_HOUR = 9
MARKET_OPEN_MINUTE = 15

# Market closing time
MARKET_CLOSE_HOUR = 15
MARKET_CLOSE_MINUTE = 30

# Best trading time slots (high probability)
BEST_MORNING_SLOT = (9, 15, 10, 30)  # 9:15 AM to 10:30 AM
BEST_AFTERNOON_SLOT = (14, 30, 15, 20)  # 2:30 PM to 3:20 PM

# Avoid trading during these times (low volume)
AVOID_TIME_SLOTS = [
    (12, 0, 13, 0),  # 12:00 PM to 1:00 PM (lunch time)
]

# ==================== MODEL SETTINGS ====================

# ML algorithm to use
# Options: 'RandomForest', 'GradientBoosting', 'XGBoost'
ML_ALGORITHM = 'GradientBoosting'

# Number of estimators (trees) in the model
N_ESTIMATORS = 100  # More = better but slower

# Learning rate (for GradientBoosting)
LEARNING_RATE = 0.1

# Maximum depth of trees
MAX_DEPTH = 5

# Train/test split ratio
TEST_SIZE = 0.2  # 20% for testing

# ==================== STOCK SELECTION ====================

# Stocks to monitor (can add/remove)
WATCHLIST = [
    'RELIANCE', 'TCS', 'HDFCBANK', 'INFY', 'ICICIBANK',
    'HINDUNILVR', 'ITC', 'SBIN', 'BHARTIARTL', 'BAJFINANCE'
]

# Liquid stocks only (minimum average volume)
MIN_AVG_VOLUME = 100000  # Skip stocks with volume < this

# ==================== PATTERN SETTINGS ====================

# Candlestick patterns to focus on
ENABLE_CANDLESTICK_PATTERNS = True

# Volume confirmation required
REQUIRE_VOLUME_CONFIRMATION = True

# Volume spike threshold (multiple of average)
VOLUME_SPIKE_THRESHOLD = 1.5  # 1.5x average volume

# ==================== TECHNICAL INDICATORS ====================

# Moving average periods
SMA_PERIODS = [5, 10, 20]
EMA_PERIODS = [5, 10]

# RSI period
RSI_PERIOD = 14
RSI_OVERBOUGHT = 70  # Above this = overbought
RSI_OVERSOLD = 30    # Below this = oversold

# MACD settings
MACD_FAST = 12
MACD_SLOW = 26
MACD_SIGNAL = 9

# Bollinger Bands
BB_PERIOD = 20
BB_STD = 2  # Standard deviations

# ==================== SIGNAL FILTERING ====================

# Minimum gap percentage to consider
MIN_GAP_PCT = 0.2  # 0.2% gap

# Filter signals by time
FILTER_BY_TIME = True

# Filter signals by volume
FILTER_BY_VOLUME = True

# Filter signals by RSI
FILTER_BY_RSI = True
RSI_FILTER_BUY_MAX = 65  # Don't buy if RSI > 65 (overbought)
RSI_FILTER_SELL_MIN = 35  # Don't sell if RSI < 35 (oversold)

# ==================== DASHBOARD SETTINGS ====================

# Auto-refresh interval for live dashboard (minutes)
DASHBOARD_REFRESH_INTERVAL = 5

# Number of top signals to display
TOP_SIGNALS_COUNT = 5

# Save signals history
SAVE_SIGNALS_HISTORY = True

# Alert settings (future feature)
ENABLE_ALERTS = False
ALERT_MIN_CONFIDENCE = 75  # Alert only if confidence > 75%

# ==================== BACKTESTING SETTINGS ====================

# Backtest data period
BACKTEST_PERIOD = '6mo'

# Transaction costs (brokerage + taxes)
TRANSACTION_COST_PCT = 0.05  # 0.05% per trade

# Slippage (difference between expected and actual price)
SLIPPAGE_PCT = 0.02  # 0.02% slippage

# ==================== ADVANCED SETTINGS ====================

# Use multiple timeframes
USE_MULTI_TIMEFRAME = False
TIMEFRAMES = ['5m', '15m']  # If enabled

# Use ensemble of models
USE_ENSEMBLE = False

# Feature importance threshold
FEATURE_IMPORTANCE_THRESHOLD = 0.01  # Remove features below this

# Auto-retrain models (days)
RETRAIN_EVERY_N_DAYS = 7

# Save models automatically
AUTO_SAVE_MODELS = True

# ==================== LOGGING SETTINGS ====================

# Enable detailed logging
ENABLE_LOGGING = True

# Log level: 'INFO', 'DEBUG', 'WARNING', 'ERROR'
LOG_LEVEL = 'INFO'

# Save logs to file
SAVE_LOGS_TO_FILE = True

# ==================== NOTIFICATIONS ====================

# Send notifications (future feature)
SEND_NOTIFICATIONS = False

# Notification methods
NOTIFICATION_METHODS = ['console']  # 'console', 'email', 'telegram'

# ==================== PERFORMANCE THRESHOLDS ====================

# Minimum model accuracy to accept
MIN_MODEL_ACCURACY = 0.55  # 55% (>50% is better than random)

# Minimum win rate for backtesting
MIN_WIN_RATE = 45  # 45%

# Minimum profit factor
MIN_PROFIT_FACTOR = 1.2  # 1.2x (profits > losses)

# Maximum drawdown acceptable
MAX_ACCEPTABLE_DRAWDOWN = -10  # -10%

# ==================== SAFETY CHECKS ====================

# Enable safety checks
ENABLE_SAFETY_CHECKS = True

# Circuit breaker: Stop trading if daily loss exceeds this
CIRCUIT_BREAKER_LOSS = 5000  # Rupees

# Maximum position size (rupees)
MAX_POSITION_SIZE = 50000  # Don't risk more than this per trade

# Diversification: Max % in single stock
MAX_SINGLE_STOCK_EXPOSURE = 20  # 20% of capital

# ==================== CUSTOMIZATION ====================

"""
HOW TO USE THIS CONFIG FILE:

1. In your trading scripts, import settings:
   from config import CONFIDENCE_THRESHOLD, INITIAL_CAPITAL
   
2. Use the variables:
   if signal['Confidence'] > CONFIDENCE_THRESHOLD:
       execute_trade()

3. Modify values above based on your:
   - Risk appetite
   - Trading style
   - Capital size
   - Time availability

4. Conservative settings:
   - CONFIDENCE_THRESHOLD = 70
   - STOP_LOSS_PCT = 0.3
   - POSITION_SIZE_PCT = 0.5
   - MAX_TRADES_PER_DAY = 2

5. Aggressive settings:
   - CONFIDENCE_THRESHOLD = 60
   - STOP_LOSS_PCT = 0.7
   - POSITION_SIZE_PCT = 0.95
   - MAX_TRADES_PER_DAY = 5

Remember: Start conservative, then adjust based on results!
"""

# ==================== QUICK PRESETS ====================

# Uncomment the preset you want to use:

# # CONSERVATIVE (Low risk, steady growth)
# CONFIDENCE_THRESHOLD = 70
# POSITION_SIZE_PCT = 0.5
# STOP_LOSS_PCT = 0.3
# TARGET_PROFIT_PCT = 0.7
# MAX_TRADES_PER_DAY = 2

# # MODERATE (Balanced risk/reward)
# CONFIDENCE_THRESHOLD = 65
# POSITION_SIZE_PCT = 0.75
# STOP_LOSS_PCT = 0.5
# TARGET_PROFIT_PCT = 1.0
# MAX_TRADES_PER_DAY = 3

# # AGGRESSIVE (High risk, high reward)
# CONFIDENCE_THRESHOLD = 60
# POSITION_SIZE_PCT = 0.95
# STOP_LOSS_PCT = 0.7
# TARGET_PROFIT_PCT = 1.5
# MAX_TRADES_PER_DAY = 5

print("✅ Configuration loaded successfully!")
print(f"   Confidence Threshold: {CONFIDENCE_THRESHOLD}%")
print(f"   Initial Capital: ₹{INITIAL_CAPITAL:,}")
print(f"   Data Period: {DATA_PERIOD}")
print(f"   Candle Interval: {CANDLE_INTERVAL}")
