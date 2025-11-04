"""
Stock Price Predictor
Developed by: Nitish
Description: Predicts stock prices using time series forecasting
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import warnings
warnings.filterwarnings('ignore')

# Try to import TensorFlow for LSTM
try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers
    TENSORFLOW_AVAILABLE = True
except ImportError:
    TENSORFLOW_AVAILABLE = False

class StockPricePredictor:
    """Stock Price Prediction System"""
    
    def __init__(self, lookback=60):
        self.lookback = lookback  # Number of days to look back
        self.scaler = MinMaxScaler(feature_range=(0, 1))
        self.model_lr = LinearRegression()
        self.model_rf = RandomForestRegressor(n_estimators=100, random_state=42)
        self.lstm_model = None
        self.use_lstm = TENSORFLOW_AVAILABLE
        
    def generate_stock_data(self, n_days=1000, initial_price=100):
        """Generate synthetic stock price data"""
        np.random.seed(42)
        
        dates = pd.date_range(start='2020-01-01', periods=n_days, freq='D')
        
        # Generate realistic stock price using random walk with drift
        prices = [initial_price]
        returns = []
        
        for i in range(1, n_days):
            # Random walk with slight upward drift
            daily_return = np.random.normal(0.0005, 0.02)  # 0.05% daily drift, 2% volatility
            new_price = prices[-1] * (1 + daily_return)
            prices.append(max(new_price, 1))  # Price can't go below 1
            returns.append(daily_return)
        
        # Calculate technical indicators
        df = pd.DataFrame({
            'date': dates,
            'close': prices,
            'returns': [0] + returns
        })
        
        # Moving averages
        df['ma_5'] = df['close'].rolling(window=5).mean()
        df['ma_20'] = df['close'].rolling(window=20).mean()
        df['ma_50'] = df['close'].rolling(window=50).mean()
        
        # Volatility
        df['volatility'] = df['returns'].rolling(window=20).std()
        
        # RSI (simplified)
        delta = df['close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        df['rsi'] = 100 - (100 / (1 + rs))
        
        # Volume (synthetic)
        df['volume'] = np.random.randint(1000000, 10000000, len(df))
        
        # Fill NaN values
        df = df.fillna(method='bfill').fillna(method='ffill')
        
        return df
    
    def create_sequences(self, data, lookback):
        """Create sequences for time series prediction"""
        X, y = [], []
        for i in range(lookback, len(data)):
            X.append(data[i-lookback:i])
            y.append(data[i])
        return np.array(X), np.array(y)
    
    def prepare_data(self, df):
        """Prepare data for training"""
        # Use multiple features
        features = ['close', 'ma_5', 'ma_20', 'ma_50', 'volatility', 'rsi']
        data = df[features].values
        
        # Scale data
        data_scaled = self.scaler.fit_transform(data)
        
        # Create sequences
        X, y = self.create_sequences(data_scaled, self.lookback)
        
        # For LSTM, y should be the close price only
        y_close = y[:, 0].reshape(-1, 1)  # First column is 'close'
        
        # For traditional ML, use flattened sequences
        X_flat = X.reshape(X.shape[0], -1)
        
        return X, X_flat, y_close, data_scaled
    
    def build_lstm_model(self, input_shape):
        """Build LSTM model"""
        model = keras.Sequential([
            layers.LSTM(50, return_sequences=True, input_shape=input_shape),
            layers.Dropout(0.2),
            layers.LSTM(50, return_sequences=False),
            layers.Dropout(0.2),
            layers.Dense(25),
            layers.Dense(1)
        ])
        
        model.compile(optimizer='adam', loss='mean_squared_error', metrics=['mae'])
        return model
    
    def train(self, X_train, X_train_flat, y_train, X_val=None, X_val_flat=None, y_val=None):
        """Train all models"""
        # Train Linear Regression
        self.model_lr.fit(X_train_flat, y_train)
        print("✅ Linear Regression trained")
        
        # Train Random Forest
        self.model_rf.fit(X_train_flat, y_train)
        print("✅ Random Forest trained")
        
        # Train LSTM if available
        if self.use_lstm:
            input_shape = (X_train.shape[1], X_train.shape[2])
            self.lstm_model = self.build_lstm_model(input_shape)
            
            if X_val is not None:
                history = self.lstm_model.fit(
                    X_train, y_train,
                    epochs=20,
                    batch_size=32,
                    validation_data=(X_val, y_val),
                    verbose=0
                )
            else:
                history = self.lstm_model.fit(
                    X_train, y_train,
                    epochs=20,
                    batch_size=32,
                    verbose=0
                )
            print("✅ LSTM model trained")
    
    def evaluate(self, X_test, X_test_flat, y_test, original_data):
        """Evaluate all models"""
        print("\n" + "="*70)
        print("MODEL EVALUATION RESULTS")
        print("="*70)
        
        # Linear Regression
        y_pred_lr = self.model_lr.predict(X_test_flat)
        rmse_lr = np.sqrt(mean_squared_error(y_test, y_pred_lr))
        mae_lr = mean_absolute_error(y_test, y_pred_lr)
        r2_lr = r2_score(y_test, y_pred_lr)
        
        print(f"\n📊 Linear Regression:")
        print(f"   RMSE: {rmse_lr:.6f}")
        print(f"   MAE:  {mae_lr:.6f}")
        print(f"   R²:   {r2_lr:.4f}")
        
        # Random Forest
        y_pred_rf = self.model_rf.predict(X_test_flat)
        rmse_rf = np.sqrt(mean_squared_error(y_test, y_pred_rf))
        mae_rf = mean_absolute_error(y_test, y_pred_rf)
        r2_rf = r2_score(y_test, y_pred_rf)
        
        print(f"\n🌲 Random Forest:")
        print(f"   RMSE: {rmse_rf:.6f}")
        print(f"   MAE:  {mae_rf:.6f}")
        print(f"   R²:   {r2_rf:.4f}")
        
        # LSTM
        if self.use_lstm:
            y_pred_lstm = self.lstm_model.predict(X_test, verbose=0)
            rmse_lstm = np.sqrt(mean_squared_error(y_test, y_pred_lstm))
            mae_lstm = mean_absolute_error(y_test, y_pred_lstm)
            r2_lstm = r2_score(y_test, y_pred_lstm)
            
            print(f"\n🧠 LSTM:")
            print(f"   RMSE: {rmse_lstm:.6f}")
            print(f"   MAE:  {mae_lstm:.6f}")
            print(f"   R²:   {r2_lstm:.4f}")
        
        print("="*70)
    
    def predict_next_days(self, last_sequence, n_days=5):
        """Predict next n days"""
        predictions = []
        current_seq = last_sequence.copy()
        
        # Use LSTM if available, else use Random Forest
        if self.use_lstm and self.lstm_model:
            for _ in range(n_days):
                # Predict next day
                pred = self.lstm_model.predict(current_seq.reshape(1, *current_seq.shape), verbose=0)
                predictions.append(pred[0, 0])
                
                # Update sequence (shift and add prediction)
                new_row = current_seq[-1].copy()
                new_row[0] = pred[0, 0]  # Update close price
                current_seq = np.vstack([current_seq[1:], new_row])
        else:
            # Use Random Forest
            for _ in range(n_days):
                pred = self.model_rf.predict(current_seq.flatten().reshape(1, -1))
                predictions.append(pred[0])
                
                new_row = current_seq[-1].copy()
                new_row[0] = pred[0]
                current_seq = np.vstack([current_seq[1:], new_row])
        
        # Inverse transform to get actual prices
        # We need to create a full feature vector to inverse transform
        pred_full = np.array([[p, p, p, p, 0.02, 50] for p in predictions])  # Approximate other features
        pred_prices = self.scaler.inverse_transform(pred_full)[:, 0]
        
        return pred_prices

def main():
    """Main function to run the stock price predictor"""
    print("📈 Stock Price Predictor")
    print("Developed by: Nitish\n")
    
    if TENSORFLOW_AVAILABLE:
        print("✅ TensorFlow available - LSTM model will be used")
    else:
        print("⚠️  TensorFlow not available - Using traditional ML only")
        print("   Install TensorFlow for LSTM: pip install tensorflow")
    
    # Initialize predictor
    predictor = StockPricePredictor(lookback=60)
    
    # Generate stock data
    print("\n📊 Generating synthetic stock price data...")
    df = predictor.generate_stock_data(n_days=1000, initial_price=100)
    print(f"✅ Generated {len(df)} days of stock data")
    print(f"   Initial Price: ₹{df['close'].iloc[0]:.2f}")
    print(f"   Final Price: ₹{df['close'].iloc[-1]:.2f}")
    print(f"   Price Range: ₹{df['close'].min():.2f} - ₹{df['close'].max():.2f}")
    
    # Prepare data
    X, X_flat, y, data_scaled = predictor.prepare_data(df)
    
    # Split data (80% train, 10% val, 10% test)
    split_idx1 = int(0.8 * len(X))
    split_idx2 = int(0.9 * len(X))
    
    X_train = X[:split_idx1]
    X_train_flat = X_flat[:split_idx1]
    y_train = y[:split_idx1]
    
    X_val = X[split_idx1:split_idx2]
    X_val_flat = X_flat[split_idx1:split_idx2]
    y_val = y[split_idx1:split_idx2]
    
    X_test = X[split_idx2:]
    X_test_flat = X_flat[split_idx2:]
    y_test = y[split_idx2:]
    
    print(f"\n📈 Training set: {len(X_train)} sequences")
    print(f"📊 Validation set: {len(X_val)} sequences")
    print(f"📊 Test set: {len(X_test)} sequences")
    
    # Train models
    print("\n🚀 Training models...")
    predictor.train(X_train, X_train_flat, y_train, X_val, X_val_flat, y_val)
    
    # Evaluate models
    print("\n📊 Evaluating models...")
    predictor.evaluate(X_test, X_test_flat, y_test, data_scaled)
    
    # Predict next days
    print("\n" + "="*70)
    print("FUTURE PRICE PREDICTIONS")
    print("="*70)
    
    last_sequence = X_test[-1]
    last_price = df['close'].iloc[-1]
    
    print(f"\n💰 Last Known Price: ₹{last_price:.2f}")
    print(f"\n📈 Predicting next 5 days...")
    
    future_prices = predictor.predict_next_days(last_sequence, n_days=5)
    
    for i, price in enumerate(future_prices, 1):
        change = price - last_price
        change_pct = (change / last_price) * 100
        print(f"   Day +{i}: ₹{price:.2f} ({change_pct:+.2f}%)")
    
    print("\n" + "="*70)
    print("⚠️  Disclaimer: This is a demonstration system with synthetic data.")
    print("    For real stock trading, consult financial advisors.")
    print("="*70)
    print("✅ Stock Price Predictor Demo Completed!")
    print("="*70)

if __name__ == "__main__":
    main()

