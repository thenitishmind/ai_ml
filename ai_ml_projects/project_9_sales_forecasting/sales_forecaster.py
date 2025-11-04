"""
Sales Forecasting System
Developed by: Nitish
Description: Forecasts future sales using time series analysis and ML
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import warnings
warnings.filterwarnings('ignore')

class SalesForecaster:
    """Sales Forecasting System"""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.model_lr = LinearRegression()
        self.model_rf = RandomForestRegressor(n_estimators=100, random_state=42)
        
    def generate_sales_data(self, n_months=36, base_sales=10000):
        """Generate sample sales data with trends and seasonality"""
        np.random.seed(42)
        
        dates = pd.date_range(start='2020-01-01', periods=n_months, freq='M')
        
        # Generate sales with trend and seasonality
        sales = []
        month = 0
        
        for date in dates:
            # Trend: slight upward growth
            trend = base_sales * (1 + 0.02 * month / 12)  # 2% annual growth
            
            # Seasonality: higher sales in Dec, lower in Jan
            seasonal = 1.0
            if date.month == 12:  # December (holiday season)
                seasonal = 1.5
            elif date.month == 1:  # January (post-holiday)
                seasonal = 0.7
            elif date.month in [6, 7, 8]:  # Summer months
                seasonal = 1.2
            elif date.month in [2, 3]:  # Low season
                seasonal = 0.8
            
            # Random noise
            noise = np.random.normal(1, 0.1)
            
            monthly_sales = trend * seasonal * noise
            sales.append(max(monthly_sales, 1000))  # Minimum sales
            month += 1
        
        # Create features
        df = pd.DataFrame({
            'date': dates,
            'sales': sales,
            'month': [d.month for d in dates],
            'quarter': [d.quarter for d in dates],
            'year': [d.year for d in dates],
            'month_sin': [np.sin(2 * np.pi * d.month / 12) for d in dates],
            'month_cos': [np.cos(2 * np.pi * d.month / 12) for d in dates],
        })
        
        # Lag features
        df['sales_lag1'] = df['sales'].shift(1)
        df['sales_lag2'] = df['sales'].shift(2)
        df['sales_lag3'] = df['sales'].shift(3)
        
        # Moving averages
        df['ma_3'] = df['sales'].rolling(window=3).mean()
        df['ma_6'] = df['sales'].rolling(window=6).mean()
        
        # Exponential moving average
        df['ema'] = df['sales'].ewm(span=6, adjust=False).mean()
        
        # Fill NaN values
        df = df.fillna(method='bfill').fillna(method='ffill')
        
        return df
    
    def prepare_features(self, df):
        """Prepare features for forecasting"""
        feature_cols = ['month', 'quarter', 'month_sin', 'month_cos',
                       'sales_lag1', 'sales_lag2', 'sales_lag3',
                       'ma_3', 'ma_6', 'ema']
        
        # Use last N months for training
        df_train = df[:-12].copy()  # All except last 12 months
        df_test = df[-12:].copy()   # Last 12 months
        
        X_train = df_train[feature_cols]
        y_train = df_train['sales']
        
        X_test = df_test[feature_cols]
        y_test = df_test['sales']
        
        return X_train, y_train, X_test, y_test, feature_cols
    
    def train(self, X_train, y_train):
        """Train models"""
        X_train_scaled = self.scaler.fit_transform(X_train)
        
        self.model_lr.fit(X_train_scaled, y_train)
        self.model_rf.fit(X_train, y_train)  # RF doesn't need scaling
        
        print("✅ Models trained successfully!")
    
    def evaluate(self, X_test, y_test):
        """Evaluate models"""
        X_test_scaled = self.scaler.transform(X_test)
        
        print("\n" + "="*70)
        print("MODEL EVALUATION RESULTS")
        print("="*70)
        
        # Linear Regression
        y_pred_lr = self.model_lr.predict(X_test_scaled)
        rmse_lr = np.sqrt(mean_squared_error(y_test, y_pred_lr))
        mae_lr = mean_absolute_error(y_test, y_pred_lr)
        r2_lr = r2_score(y_test, y_pred_lr)
        mape_lr = np.mean(np.abs((y_test - y_pred_lr) / y_test)) * 100
        
        print(f"\n📊 Linear Regression:")
        print(f"   RMSE:  ₹{rmse_lr:,.2f}")
        print(f"   MAE:   ₹{mae_lr:,.2f}")
        print(f"   MAPE:  {mape_lr:.2f}%")
        print(f"   R²:    {r2_lr:.4f}")
        
        # Random Forest
        y_pred_rf = self.model_rf.predict(X_test)
        rmse_rf = np.sqrt(mean_squared_error(y_test, y_pred_rf))
        mae_rf = mean_absolute_error(y_test, y_pred_rf)
        r2_rf = r2_score(y_test, y_pred_rf)
        mape_rf = np.mean(np.abs((y_test - y_pred_rf) / y_test)) * 100
        
        print(f"\n🌲 Random Forest:")
        print(f"   RMSE:  ₹{rmse_rf:,.2f}")
        print(f"   MAE:   ₹{mae_rf:,.2f}")
        print(f"   MAPE:  {mape_rf:.2f}%")
        print(f"   R²:    {r2_rf:.4f}")
        
        print("="*70)
        
        return {
            'lr': {'predictions': y_pred_lr, 'rmse': rmse_lr, 'mae': mae_lr, 'r2': r2_lr},
            'rf': {'predictions': y_pred_rf, 'rmse': rmse_rf, 'mae': mae_rf, 'r2': r2_rf}
        }
    
    def forecast_future(self, df, n_months=12, feature_cols=None):
        """Forecast future sales"""
        if feature_cols is None:
            feature_cols = ['month', 'quarter', 'month_sin', 'month_cos',
                           'sales_lag1', 'sales_lag2', 'sales_lag3',
                           'ma_3', 'ma_6', 'ema']
        
        last_date = df['date'].iloc[-1]
        future_dates = pd.date_range(
            start=last_date + pd.DateOffset(months=1),
            periods=n_months,
            freq='M'
        )
        
        forecasts_lr = []
        forecasts_rf = []
        
        # Use last values as starting point
        current_data = df.iloc[-1:].copy()
        
        for future_date in future_dates:
            # Create feature row
            features = pd.DataFrame({
                'month': [future_date.month],
                'quarter': [future_date.quarter],
                'month_sin': [np.sin(2 * np.pi * future_date.month / 12)],
                'month_cos': [np.cos(2 * np.pi * future_date.month / 12)],
                'sales_lag1': [current_data['sales'].iloc[-1]],
                'sales_lag2': [current_data['sales'].iloc[-2] if len(current_data) > 1 else current_data['sales'].iloc[-1]],
                'sales_lag3': [current_data['sales'].iloc[-3] if len(current_data) > 2 else current_data['sales'].iloc[-1]],
                'ma_3': [current_data['sales'].tail(3).mean()],
                'ma_6': [current_data['sales'].tail(6).mean()],
                'ema': [current_data['sales'].iloc[-1]]
            })
            
            # Predict
            features_scaled = self.scaler.transform(features)
            pred_lr = self.model_lr.predict(features_scaled)[0]
            pred_rf = self.model_rf.predict(features)[0]
            
            forecasts_lr.append(pred_lr)
            forecasts_rf.append(pred_rf)
            
            # Update current_data with prediction (for next iteration)
            new_row = current_data.iloc[-1:].copy()
            new_row['date'] = future_date
            new_row['sales'] = (pred_lr + pred_rf) / 2
            new_row['month'] = future_date.month
            new_row['quarter'] = future_date.quarter
            current_data = pd.concat([current_data, new_row], ignore_index=True)
        
        return future_dates, forecasts_lr, forecasts_rf

def main():
    """Main function to run the sales forecaster"""
    print("💼 Sales Forecasting System")
    print("Developed by: Nitish\n")
    
    # Initialize forecaster
    forecaster = SalesForecaster()
    
    # Generate sales data
    print("📊 Generating sample sales data...")
    df = forecaster.generate_sales_data(n_months=36, base_sales=10000)
    print(f"✅ Generated {len(df)} months of sales data")
    print(f"   Date Range: {df['date'].min().date()} to {df['date'].max().date()}")
    print(f"   Sales Range: ₹{df['sales'].min():,.2f} - ₹{df['sales'].max():,.2f}")
    print(f"   Average Sales: ₹{df['sales'].mean():,.2f}")
    
    # Display sample data
    print("\n📋 Sample Sales Data:")
    print(df[['date', 'sales', 'month', 'quarter']].head(12))
    
    # Prepare features
    print("\n🔧 Preparing features...")
    X_train, y_train, X_test, y_test, feature_cols = forecaster.prepare_features(df)
    
    print(f"\n📈 Training set: {len(X_train)} months")
    print(f"📊 Test set: {len(X_test)} months")
    
    # Train models
    print("\n🚀 Training models...")
    forecaster.train(X_train, y_train)
    
    # Evaluate models
    print("\n📊 Evaluating models on test set...")
    results = forecaster.evaluate(X_test, y_test)
    
    # Forecast future
    print("\n" + "="*70)
    print("FUTURE SALES FORECAST")
    print("="*70)
    
    print("\n🔮 Forecasting next 12 months...")
    future_dates, forecasts_lr, forecasts_rf = forecaster.forecast_future(
        df, n_months=12, feature_cols=feature_cols
    )
    
    print("\n📅 Month-by-Month Forecast:")
    for i, (date, pred_lr, pred_rf) in enumerate(zip(future_dates, forecasts_lr, forecasts_rf), 1):
        avg_pred = (pred_lr + pred_rf) / 2
        print(f"   {date.strftime('%Y-%m')}: ₹{avg_pred:,.2f} "
              f"(LR: ₹{pred_lr:,.2f}, RF: ₹{pred_rf:,.2f})")
    
    # Summary statistics
    avg_forecast = np.mean([(l + r) / 2 for l, r in zip(forecasts_lr, forecasts_rf)])
    total_forecast = sum([(l + r) / 2 for l, r in zip(forecasts_lr, forecasts_rf)])
    
    print(f"\n📊 Forecast Summary:")
    print(f"   Average Monthly Sales: ₹{avg_forecast:,.2f}")
    print(f"   Total Annual Sales: ₹{total_forecast:,.2f}")
    print(f"   Current Average: ₹{df['sales'].tail(12).mean():,.2f}")
    print(f"   Growth Estimate: {((avg_forecast / df['sales'].tail(12).mean()) - 1) * 100:.2f}%")
    
    print("\n" + "="*70)
    print("✅ Sales Forecasting Demo Completed!")
    print("="*70)

if __name__ == "__main__":
    main()

