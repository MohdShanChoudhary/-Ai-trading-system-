"""
AI-Powered Intraday Trading System for Nifty 50 Stocks
Analyzes patterns, volume, timing and gives BUY/SELL signals
"""

import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# For ML
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Technical indicators
try:
    import talib
    TALIB_AVAILABLE = True
except ImportError:
    TALIB_AVAILABLE = False
    print("Note: TA-Lib not installed. Using manual calculations.")

class InradayTradingAI:
    """
    AI system that learns from historical data and predicts intraday movements
    """
    
    def __init__(self, symbol):
        self.symbol = symbol
        self.model = None
        self.data = None
        self.features = []
        
    def fetch_historical_data(self, period='6mo', interval='5m'):
        """
        Fetch historical intraday data
        period: '1mo', '3mo', '6mo', '1y'
        interval: '1m', '5m', '15m', '30m', '1h'
        """
        print(f"📥 Downloading data for {self.symbol}...")
        
        # For NSE stocks, add .NS suffix
        ticker = f"{self.symbol}.NS"
        
        try:
            self.data = yf.download(ticker, period=period, interval=interval, progress=False)
            
            if self.data.empty:
                print(f"❌ No data found for {self.symbol}")
                return False
            
            print(f"✅ Downloaded {len(self.data)} candles")
            return True
            
        except Exception as e:
            print(f"❌ Error fetching data: {e}")
            return False
    
    def calculate_technical_indicators(self):
        """
        Calculate all technical indicators and features
        """
        print("🔧 Calculating technical indicators...")
        
        df = self.data.copy()
        
        # Basic price features
        df['Hour'] = df.index.hour
        df['Minute'] = df.index.minute
        df['DayOfWeek'] = df.index.dayofweek
        
        # Price changes
        df['Price_Change'] = df['Close'] - df['Open']
        df['Price_Change_Pct'] = (df['Close'] - df['Open']) / df['Open'] * 100
        
        # Gap calculation (opening vs previous close)
        df['Gap'] = df['Open'] - df['Close'].shift(1)
        df['Gap_Pct'] = (df['Open'] - df['Close'].shift(1)) / df['Close'].shift(1) * 100
        
        # Candle body and shadows
        df['Body'] = abs(df['Close'] - df['Open'])
        df['Upper_Shadow'] = df['High'] - df[['Open', 'Close']].max(axis=1)
        df['Lower_Shadow'] = df[['Open', 'Close']].min(axis=1) - df['Low']
        df['Total_Range'] = df['High'] - df['Low']
        
        # Body to range ratio
        df['Body_Range_Ratio'] = df['Body'] / (df['Total_Range'] + 0.0001)
        
        # Candlestick patterns (manual)
        df['Is_Bullish'] = (df['Close'] > df['Open']).astype(int)
        df['Is_Doji'] = (df['Body'] < df['Total_Range'] * 0.1).astype(int)
        df['Is_Hammer'] = ((df['Lower_Shadow'] > df['Body'] * 2) & 
                           (df['Upper_Shadow'] < df['Body'])).astype(int)
        df['Is_Shooting_Star'] = ((df['Upper_Shadow'] > df['Body'] * 2) & 
                                  (df['Lower_Shadow'] < df['Body'])).astype(int)
        
        # Moving Averages
        df['SMA_5'] = df['Close'].rolling(window=5).mean()
        df['SMA_10'] = df['Close'].rolling(window=10).mean()
        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['EMA_5'] = df['Close'].ewm(span=5, adjust=False).mean()
        df['EMA_10'] = df['Close'].ewm(span=10, adjust=False).mean()
        
        # Price position relative to MAs
        df['Price_vs_SMA5'] = (df['Close'] - df['SMA_5']) / df['SMA_5'] * 100
        df['Price_vs_SMA10'] = (df['Close'] - df['SMA_10']) / df['SMA_10'] * 100
        
        # Volume analysis
        df['Volume_MA5'] = df['Volume'].rolling(window=5).mean()
        df['Volume_Ratio'] = df['Volume'] / (df['Volume_MA5'] + 1)
        df['High_Volume'] = (df['Volume'] > df['Volume_MA5'] * 1.5).astype(int)
        
        # RSI (manual calculation)
        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / (loss + 0.0001)
        df['RSI'] = 100 - (100 / (1 + rs))
        
        # MACD (manual)
        exp1 = df['Close'].ewm(span=12, adjust=False).mean()
        exp2 = df['Close'].ewm(span=26, adjust=False).mean()
        df['MACD'] = exp1 - exp2
        df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
        df['MACD_Hist'] = df['MACD'] - df['MACD_Signal']
        
        # Bollinger Bands
        df['BB_Middle'] = df['Close'].rolling(window=20).mean()
        bb_std = df['Close'].rolling(window=20).std()
        df['BB_Upper'] = df['BB_Middle'] + (bb_std * 2)
        df['BB_Lower'] = df['BB_Middle'] - (bb_std * 2)
        df['BB_Position'] = (df['Close'] - df['BB_Lower']) / (df['BB_Upper'] - df['BB_Lower'])
        
        # Momentum
        df['Momentum'] = df['Close'] - df['Close'].shift(5)
        df['ROC'] = (df['Close'] - df['Close'].shift(10)) / df['Close'].shift(10) * 100
        
        # Previous candles analysis
        df['Prev_Bullish'] = df['Is_Bullish'].shift(1)
        df['Prev_Volume_Ratio'] = df['Volume_Ratio'].shift(1)
        df['Consecutive_Bullish'] = df['Is_Bullish'].rolling(window=3).sum()
        
        # Target: Next candle direction (what we want to predict)
        # 1 = price will go up, 0 = price will go down
        df['Future_Return'] = (df['Close'].shift(-1) - df['Close']) / df['Close'] * 100
        df['Target'] = (df['Future_Return'] > 0.05).astype(int)  # 0.05% threshold
        
        self.data = df
        print(f"✅ Calculated {len(df.columns)} features")
        
    def prepare_training_data(self):
        """
        Prepare features and target for ML model
        """
        print("🎯 Preparing training data...")
        
        # Select features for model
        self.features = [
            'Hour', 'Minute', 'DayOfWeek',
            'Price_Change_Pct', 'Gap_Pct',
            'Body_Range_Ratio', 'Is_Bullish', 'Is_Doji', 'Is_Hammer', 'Is_Shooting_Star',
            'Price_vs_SMA5', 'Price_vs_SMA10',
            'Volume_Ratio', 'High_Volume',
            'RSI', 'MACD_Hist', 'BB_Position',
            'Momentum', 'ROC',
            'Prev_Bullish', 'Prev_Volume_Ratio', 'Consecutive_Bullish'
        ]
        
        # Remove NaN values
        df_clean = self.data.dropna()
        
        X = df_clean[self.features]
        y = df_clean['Target']
        
        print(f"✅ Training samples: {len(X)}")
        print(f"   Bullish signals: {y.sum()} ({y.sum()/len(y)*100:.1f}%)")
        print(f"   Bearish signals: {len(y)-y.sum()} ({(len(y)-y.sum())/len(y)*100:.1f}%)")
        
        return X, y
    
    def train_model(self):
        """
        Train the ML model
        """
        print("\n🤖 Training AI Model...")
        
        X, y = self.prepare_training_data()
        
        # Split data: 80% training, 20% testing
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, shuffle=False  # Don't shuffle to maintain time order
        )
        
        # Use Gradient Boosting (works well for trading)
        self.model = GradientBoostingClassifier(
            n_estimators=100,
            learning_rate=0.1,
            max_depth=5,
            random_state=42
        )
        
        print("   Training in progress...")
        self.model.fit(X_train, y_train)
        
        # Test accuracy
        y_pred = self.model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        print(f"\n✅ Model Training Complete!")
        print(f"   Accuracy on test data: {accuracy*100:.2f}%")
        
        # Feature importance
        feature_importance = pd.DataFrame({
            'Feature': self.features,
            'Importance': self.model.feature_importances_
        }).sort_values('Importance', ascending=False)
        
        print("\n📊 Top 10 Most Important Features:")
        print(feature_importance.head(10).to_string(index=False))
        
        return accuracy
    
    def get_live_signal(self, current_data=None):
        """
        Get BUY/SELL signal for current market condition
        """
        if self.model is None:
            print("❌ Model not trained yet!")
            return None
        
        if current_data is None:
            # Use latest data point
            current_data = self.data[self.features].iloc[-1:].copy()
        
        # Get prediction
        prediction = self.model.predict(current_data)[0]
        probability = self.model.predict_proba(current_data)[0]
        
        signal = "BUY" if prediction == 1 else "SELL"
        confidence = probability[prediction] * 100
        
        result = {
            'Signal': signal,
            'Confidence': confidence,
            'Probability_Up': probability[1] * 100,
            'Probability_Down': probability[0] * 100,
            'Timestamp': datetime.now()
        }
        
        return result
    
    def save_model(self, filename='trading_model.pkl'):
        """Save trained model to disk"""
        joblib.dump(self.model, filename)
        print(f"💾 Model saved to {filename}")
    
    def load_model(self, filename='trading_model.pkl'):
        """Load trained model from disk"""
        self.model = joblib.load(filename)
        print(f"📂 Model loaded from {filename}")


# Nifty 50 Stock List
NIFTY_50_STOCKS = [
    'RELIANCE', 'TCS', 'HDFCBANK', 'INFY', 'ICICIBANK',
    'HINDUNILVR', 'ITC', 'SBIN', 'BHARTIARTL', 'BAJFINANCE',
    'KOTAKBANK', 'LT', 'ASIANPAINT', 'HCLTECH', 'AXISBANK',
    'MARUTI', 'SUNPHARMA', 'TITAN', 'ULTRACEMCO', 'NESTLEIND',
    'WIPRO', 'ONGC', 'NTPC', 'POWERGRID', 'M&M',
    'TECHM', 'TATAMOTORS', 'BAJAJFINSV', 'ADANIPORTS', 'COALINDIA',
    'TATASTEEL', 'HINDALCO', 'JSWSTEEL', 'INDUSINDBK', 'GRASIM',
    'CIPLA', 'DRREDDY', 'DIVISLAB', 'EICHERMOT', 'UPL',
    'BRITANNIA', 'APOLLOHOSP', 'HEROMOTOCO', 'BAJAJ-AUTO', 'TATACONSUM',
    'SBILIFE', 'HDFCLIFE', 'BPCL', 'IOC', 'ADANIENT'
]


def analyze_stock(symbol, train=True):
    """
    Complete analysis pipeline for a stock
    """
    print(f"\n{'='*60}")
    print(f"📈 ANALYZING: {symbol}")
    print(f"{'='*60}\n")
    
    # Initialize AI system
    ai = InradayTradingAI(symbol)
    
    # Step 1: Get data
    if not ai.fetch_historical_data(period='3mo', interval='5m'):
        return None
    
    # Step 2: Calculate indicators
    ai.calculate_technical_indicators()
    
    # Step 3: Train model
    if train:
        accuracy = ai.train_model()
    
    # Step 4: Get current signal
    signal = ai.get_live_signal()
    
    if signal:
        print(f"\n🎯 CURRENT SIGNAL:")
        print(f"   Action: {signal['Signal']}")
        print(f"   Confidence: {signal['Confidence']:.1f}%")
        print(f"   Probability Up: {signal['Probability_Up']:.1f}%")
        print(f"   Probability Down: {signal['Probability_Down']:.1f}%")
    
    return ai


if __name__ == "__main__":
    print("🚀 AI-Powered Intraday Trading System")
    print("=" * 60)
    
    # Example: Analyze Reliance
    stock = 'RELIANCE'
    ai_system = analyze_stock(stock, train=True)
    
    if ai_system:
        # Save model for future use
        ai_system.save_model(f'{stock}_model.pkl')
        
        print("\n" + "="*60)
        print("✅ Analysis Complete!")
        print("\nTo analyze another stock, use:")
        print("  ai_system = analyze_stock('TCS', train=True)")
