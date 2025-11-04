"""
Customer Churn Prediction
Developed by: Nitish
Description: Predicts customer churn using machine learning
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, classification_report
import warnings
warnings.filterwarnings('ignore')

class CustomerChurnPredictor:
    """Customer Churn Prediction System"""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.model_rf = RandomForestClassifier(n_estimators=100, random_state=42)
        self.model_gb = GradientBoostingClassifier(n_estimators=100, random_state=42)
        self.model_lr = LogisticRegression(random_state=42, max_iter=1000)
        
    def generate_sample_data(self, n_samples=2000):
        """Generate sample customer data"""
        np.random.seed(42)
        
        # Generate features
        tenure = np.random.randint(1, 73, n_samples)  # 1-72 months
        monthly_charges = np.random.uniform(20, 120, n_samples)
        total_charges = tenure * monthly_charges + np.random.normal(0, 100, n_samples)
        contract_type = np.random.choice([0, 1, 2], n_samples, p=[0.5, 0.3, 0.2])  # Month-to-month, One year, Two year
        payment_method = np.random.choice([0, 1, 2, 3], n_samples, p=[0.4, 0.3, 0.2, 0.1])  # Various methods
        internet_service = np.random.choice([0, 1, 2], n_samples, p=[0.2, 0.4, 0.4])
        tech_support = np.random.choice([0, 1], n_samples, p=[0.6, 0.4])
        streaming_tv = np.random.choice([0, 1], n_samples, p=[0.5, 0.5])
        streaming_movies = np.random.choice([0, 1], n_samples, p=[0.5, 0.5])
        
        # Generate churn (dependent on features)
        churn_prob = (
            (tenure < 12) * 0.3 +
            (monthly_charges > 80) * 0.2 +
            (contract_type == 0) * 0.25 +
            (tech_support == 0) * 0.15 +
            np.random.normal(0, 0.1, n_samples)
        )
        churn = (churn_prob > 0.5).astype(int)
        
        data = pd.DataFrame({
            'tenure': tenure,
            'monthly_charges': monthly_charges,
            'total_charges': total_charges,
            'contract_type': contract_type,
            'payment_method': payment_method,
            'internet_service': internet_service,
            'tech_support': tech_support,
            'streaming_tv': streaming_tv,
            'streaming_movies': streaming_movies,
            'churn': churn
        })
        
        return data
    
    def prepare_data(self, df):
        """Prepare data for training"""
        feature_cols = ['tenure', 'monthly_charges', 'total_charges', 'contract_type',
                       'payment_method', 'internet_service', 'tech_support', 
                       'streaming_tv', 'streaming_movies']
        X = df[feature_cols]
        y = df['churn']
        return X, y
    
    def train(self, X_train, y_train):
        """Train all models"""
        X_train_scaled = self.scaler.fit_transform(X_train)
        
        # Train models
        self.model_rf.fit(X_train, y_train)  # RF doesn't need scaling
        self.model_gb.fit(X_train, y_train)  # GB doesn't need scaling
        self.model_lr.fit(X_train_scaled, y_train)
        
        print("✅ All models trained successfully!")
    
    def evaluate(self, X_test, y_test):
        """Evaluate all models"""
        X_test_scaled = self.scaler.transform(X_test)
        
        models = {
            'Random Forest': (self.model_rf, X_test),
            'Gradient Boosting': (self.model_gb, X_test),
            'Logistic Regression': (self.model_lr, X_test_scaled)
        }
        
        results = {}
        
        print("\n" + "="*70)
        print("MODEL EVALUATION RESULTS")
        print("="*70)
        
        for name, (model, X_test_model) in models.items():
            y_pred = model.predict(X_test_model)
            y_pred_proba = model.predict_proba(X_test_model)[:, 1]
            
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred)
            recall = recall_score(y_test, y_pred)
            f1 = f1_score(y_test, y_pred)
            roc_auc = roc_auc_score(y_test, y_pred_proba)
            
            results[name] = {
                'accuracy': accuracy,
                'precision': precision,
                'recall': recall,
                'f1': f1,
                'roc_auc': roc_auc
            }
            
            print(f"\n📊 {name}:")
            print(f"   Accuracy:  {accuracy:.4f}")
            print(f"   Precision: {precision:.4f}")
            print(f"   Recall:    {recall:.4f}")
            print(f"   F1 Score:  {f1:.4f}")
            print(f"   ROC-AUC:   {roc_auc:.4f}")
        
        print("="*70)
        
        # Feature importance for Random Forest
        print("\n📈 Top 5 Most Important Features (Random Forest):")
        feature_importance = pd.DataFrame({
            'feature': X_test.columns,
            'importance': self.model_rf.feature_importances_
        }).sort_values('importance', ascending=False)
        
        for idx, row in feature_importance.head(5).iterrows():
            print(f"   {row['feature']}: {row['importance']:.4f}")
        
        return results
    
    def predict(self, customer_data):
        """Predict churn probability for a customer"""
        customer_df = pd.DataFrame([customer_data])
        customer_scaled = self.scaler.transform(customer_df)
        
        # Predictions
        prob_rf = self.model_rf.predict_proba(customer_df)[0][1]
        prob_gb = self.model_gb.predict_proba(customer_df)[0][1]
        prob_lr = self.model_lr.predict_proba(customer_scaled)[0][1]
        
        avg_prob = (prob_rf + prob_gb + prob_lr) / 3
        
        return {
            'random_forest_prob': prob_rf,
            'gradient_boosting_prob': prob_gb,
            'logistic_regression_prob': prob_lr,
            'average_probability': avg_prob,
            'churn_risk': 'High' if avg_prob > 0.5 else 'Medium' if avg_prob > 0.3 else 'Low'
        }

def main():
    """Main function to run the customer churn predictor"""
    print("👥 Customer Churn Predictor")
    print("Developed by: Nitish\n")
    
    # Initialize predictor
    predictor = CustomerChurnPredictor()
    
    # Generate sample data
    print("📊 Generating sample customer data...")
    data = predictor.generate_sample_data(2000)
    print(f"✅ Generated {len(data)} customer records\n")
    
    # Display sample data
    print("Sample Data:")
    print(data.head())
    print(f"\nChurn Distribution:")
    print(data['churn'].value_counts())
    print(f"Churn Rate: {data['churn'].mean():.2%}")
    
    # Prepare data
    X, y = predictor.prepare_data(data)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\n📈 Training set: {len(X_train)} customers")
    print(f"📊 Test set: {len(X_test)} customers")
    
    # Train models
    print("\n🚀 Training models...")
    predictor.train(X_train, y_train)
    
    # Evaluate models
    results = predictor.evaluate(X_test, y_test)
    
    # Predict churn for sample customers
    print("\n" + "="*70)
    print("SAMPLE CUSTOMER CHURN PREDICTIONS")
    print("="*70)
    
    sample_customers = [
        {
            "name": "High Risk Customer",
            "tenure": 5,
            "monthly_charges": 95,
            "total_charges": 475,
            "contract_type": 0,  # Month-to-month
            "payment_method": 0,
            "internet_service": 2,
            "tech_support": 0,
            "streaming_tv": 1,
            "streaming_movies": 1
        },
        {
            "name": "Low Risk Customer",
            "tenure": 36,
            "monthly_charges": 65,
            "total_charges": 2340,
            "contract_type": 2,  # Two year
            "payment_method": 1,
            "internet_service": 2,
            "tech_support": 1,
            "streaming_tv": 1,
            "streaming_movies": 1
        },
        {
            "name": "Medium Risk Customer",
            "tenure": 18,
            "monthly_charges": 75,
            "total_charges": 1350,
            "contract_type": 1,  # One year
            "payment_method": 2,
            "internet_service": 1,
            "tech_support": 0,
            "streaming_tv": 0,
            "streaming_movies": 0
        }
    ]
    
    for customer in sample_customers:
        customer_data = {k: v for k, v in customer.items() if k != 'name'}
        prediction = predictor.predict(customer_data)
        
        print(f"\n👤 {customer['name']}:")
        print(f"   Tenure: {customer['tenure']} months, Monthly Charges: ${customer['monthly_charges']:.2f}")
        print(f"   Churn Probability (RF):  {prediction['random_forest_prob']:.2%}")
        print(f"   Churn Probability (GB):  {prediction['gradient_boosting_prob']:.2%}")
        print(f"   Churn Probability (LR):  {prediction['logistic_regression_prob']:.2%}")
        print(f"   🎯 Average Probability:  {prediction['average_probability']:.2%}")
        print(f"   ⚠️  Churn Risk Level:    {prediction['churn_risk']}")
    
    print("\n" + "="*70)
    print("✅ Customer Churn Predictor Demo Completed!")
    print("="*70)

if __name__ == "__main__":
    main()

