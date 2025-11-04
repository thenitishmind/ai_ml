"""
House Price Predictor
Developed by: Nitish
Description: Predicts house prices using Linear Regression and Random Forest
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import warnings
warnings.filterwarnings('ignore')

class HousePricePredictor:
    """House Price Prediction System"""
    
    def __init__(self):
        self.model_lr = LinearRegression()
        self.model_rf = RandomForestRegressor(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        
    def generate_sample_data(self, n_samples=500):
        """Generate sample house price data"""
        np.random.seed(42)
        
        # Generate features
        area = np.random.randint(800, 5000, n_samples)
        bedrooms = np.random.randint(1, 6, n_samples)
        bathrooms = np.random.randint(1, 5, n_samples)
        age = np.random.randint(0, 50, n_samples)
        location_score = np.random.uniform(5, 10, n_samples)
        
        # Generate price (with some noise)
        price = (area * 2000 + 
                bedrooms * 50000 + 
                bathrooms * 30000 - 
                age * 2000 + 
                location_score * 40000 + 
                np.random.normal(0, 50000, n_samples))
        
        price = np.maximum(price, 500000)  # Minimum price
        
        data = pd.DataFrame({
            'area': area,
            'bedrooms': bedrooms,
            'bathrooms': bathrooms,
            'age': age,
            'location_score': location_score,
            'price': price
        })
        
        return data
    
    def prepare_data(self, df):
        """Prepare data for training"""
        X = df[['area', 'bedrooms', 'bathrooms', 'age', 'location_score']]
        y = df['price']
        return X, y
    
    def train(self, X_train, y_train):
        """Train both models"""
        # Scale features for Linear Regression
        X_train_scaled = self.scaler.fit_transform(X_train)
        
        # Train Linear Regression
        self.model_lr.fit(X_train_scaled, y_train)
        
        # Train Random Forest (doesn't need scaling)
        self.model_rf.fit(X_train, y_train)
        
        print("✅ Models trained successfully!")
    
    def evaluate(self, X_test, y_test):
        """Evaluate models"""
        X_test_scaled = self.scaler.transform(X_test)
        
        # Linear Regression predictions
        y_pred_lr = self.model_lr.predict(X_test_scaled)
        
        # Random Forest predictions
        y_pred_rf = self.model_rf.predict(X_test)
        
        # Calculate metrics for Linear Regression
        mse_lr = mean_squared_error(y_test, y_pred_lr)
        rmse_lr = np.sqrt(mse_lr)
        r2_lr = r2_score(y_test, y_pred_lr)
        mae_lr = mean_absolute_error(y_test, y_pred_lr)
        
        # Calculate metrics for Random Forest
        mse_rf = mean_squared_error(y_test, y_pred_rf)
        rmse_rf = np.sqrt(mse_rf)
        r2_rf = r2_score(y_test, y_pred_rf)
        mae_rf = mean_absolute_error(y_test, y_pred_rf)
        
        print("\n" + "="*60)
        print("MODEL EVALUATION RESULTS")
        print("="*60)
        
        print("\n📊 Linear Regression:")
        print(f"   RMSE: ₹{rmse_lr:,.2f}")
        print(f"   MAE:  ₹{mae_lr:,.2f}")
        print(f"   R²:   {r2_lr:.4f}")
        
        print("\n🌲 Random Forest:")
        print(f"   RMSE: ₹{rmse_rf:,.2f}")
        print(f"   MAE:  ₹{mae_rf:,.2f}")
        print(f"   R²:   {r2_rf:.4f}")
        print("="*60)
        
        return {
            'lr': {'rmse': rmse_lr, 'mae': mae_lr, 'r2': r2_lr},
            'rf': {'rmse': rmse_rf, 'mae': mae_rf, 'r2': r2_rf}
        }
    
    def predict(self, area, bedrooms, bathrooms, age, location_score):
        """Predict house price for given features"""
        features = np.array([[area, bedrooms, bathrooms, age, location_score]])
        features_scaled = self.scaler.transform(features)
        
        price_lr = self.model_lr.predict(features_scaled)[0]
        price_rf = self.model_rf.predict(features)[0]
        
        return {
            'linear_regression': price_lr,
            'random_forest': price_rf,
            'average': (price_lr + price_rf) / 2
        }

def main():
    """Main function to run the house price predictor"""
    print("🏠 House Price Predictor")
    print("Developed by: Nitish\n")
    
    # Initialize predictor
    predictor = HousePricePredictor()
    
    # Generate sample data
    print("📊 Generating sample house data...")
    data = predictor.generate_sample_data(500)
    print(f"✅ Generated {len(data)} house records\n")
    
    # Display sample data
    print("Sample Data:")
    print(data.head())
    print(f"\nData Statistics:")
    print(data.describe())
    
    # Prepare data
    X, y = predictor.prepare_data(data)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print(f"\n📈 Training set: {len(X_train)} samples")
    print(f"📊 Test set: {len(X_test)} samples")
    
    # Train models
    print("\n🚀 Training models...")
    predictor.train(X_train, y_train)
    
    # Evaluate models
    metrics = predictor.evaluate(X_test, y_test)
    
    # Make predictions on sample houses
    print("\n" + "="*60)
    print("SAMPLE PREDICTIONS")
    print("="*60)
    
    sample_houses = [
        {"name": "Modern Apartment", "area": 1200, "bedrooms": 2, "bathrooms": 2, "age": 5, "location_score": 8.5},
        {"name": "Luxury Villa", "area": 3500, "bedrooms": 4, "bathrooms": 3, "age": 2, "location_score": 9.5},
        {"name": "Budget Home", "area": 900, "bedrooms": 2, "bathrooms": 1, "age": 15, "location_score": 6.5},
    ]
    
    for house in sample_houses:
        predictions = predictor.predict(
            house["area"], 
            house["bedrooms"], 
            house["bathrooms"], 
            house["age"], 
            house["location_score"]
        )
        
        print(f"\n🏡 {house['name']}:")
        print(f"   Area: {house['area']} sqft, Bedrooms: {house['bedrooms']}, Bathrooms: {house['bathrooms']}")
        print(f"   Age: {house['age']} years, Location Score: {house['location_score']}/10")
        print(f"   💰 Predicted Price (LR): ₹{predictions['linear_regression']:,.2f}")
        print(f"   💰 Predicted Price (RF): ₹{predictions['random_forest']:,.2f}")
        print(f"   💰 Average Prediction: ₹{predictions['average']:,.2f}")
    
    print("\n" + "="*60)
    print("✅ House Price Predictor Demo Completed!")
    print("="*60)

if __name__ == "__main__":
    main()

