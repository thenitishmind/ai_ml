"""
Diabetes Prediction System
Developed by: Nitish
Description: Predicts diabetes risk based on medical parameters
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, classification_report
import warnings
warnings.filterwarnings('ignore')

class DiabetesPredictor:
    """Diabetes Prediction System"""
    
    def __init__(self):
        self.scaler = StandardScaler()
        self.model_lr = LogisticRegression(random_state=42, max_iter=1000)
        self.model_rf = RandomForestClassifier(n_estimators=100, random_state=42)
        self.model_svm = SVC(kernel='rbf', probability=True, random_state=42)
        
    def generate_sample_data(self, n_samples=1000):
        """Generate sample medical data"""
        np.random.seed(42)
        
        # Generate medical parameters
        pregnancies = np.random.randint(0, 18, n_samples)
        glucose = np.random.randint(50, 250, n_samples)
        blood_pressure = np.random.randint(40, 130, n_samples)
        skin_thickness = np.random.randint(10, 100, n_samples)
        insulin = np.random.randint(0, 850, n_samples)
        bmi = np.random.uniform(15, 50, n_samples)
        diabetes_pedigree = np.random.uniform(0.08, 2.5, n_samples)
        age = np.random.randint(20, 85, n_samples)
        
        # Generate diabetes outcome based on risk factors
        diabetes_risk = (
            (glucose > 140) * 0.3 +
            (bmi > 30) * 0.2 +
            (age > 45) * 0.15 +
            (blood_pressure > 90) * 0.1 +
            (insulin > 200) * 0.15 +
            (pregnancies > 5) * 0.1 +
            np.random.normal(0, 0.1, n_samples)
        )
        
        outcome = (diabetes_risk > 0.5).astype(int)
        
        data = pd.DataFrame({
            'pregnancies': pregnancies,
            'glucose': glucose,
            'blood_pressure': blood_pressure,
            'skin_thickness': skin_thickness,
            'insulin': insulin,
            'bmi': bmi,
            'diabetes_pedigree': diabetes_pedigree,
            'age': age,
            'outcome': outcome
        })
        
        return data
    
    def prepare_data(self, df):
        """Prepare data for training"""
        feature_cols = ['pregnancies', 'glucose', 'blood_pressure', 'skin_thickness',
                       'insulin', 'bmi', 'diabetes_pedigree', 'age']
        X = df[feature_cols]
        y = df['outcome']
        return X, y
    
    def train(self, X_train, y_train):
        """Train all models"""
        X_train_scaled = self.scaler.fit_transform(X_train)
        
        self.model_lr.fit(X_train_scaled, y_train)
        self.model_rf.fit(X_train, y_train)  # RF doesn't need scaling
        self.model_svm.fit(X_train_scaled, y_train)
        
        print("✅ All models trained successfully!")
    
    def evaluate(self, X_test, y_test):
        """Evaluate all models"""
        X_test_scaled = self.scaler.transform(X_test)
        
        models = {
            'Logistic Regression': (self.model_lr, X_test_scaled),
            'Random Forest': (self.model_rf, X_test),
            'SVM': (self.model_svm, X_test_scaled)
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
        
        # Feature importance
        print("\n📈 Top 5 Most Important Features (Random Forest):")
        feature_importance = pd.DataFrame({
            'feature': X_test.columns,
            'importance': self.model_rf.feature_importances_
        }).sort_values('importance', ascending=False)
        
        for idx, row in feature_importance.head(5).iterrows():
            print(f"   {row['feature']}: {row['importance']:.4f}")
        
        return results
    
    def predict(self, patient_data):
        """Predict diabetes risk for a patient"""
        patient_df = pd.DataFrame([patient_data])
        patient_scaled = self.scaler.transform(patient_df)
        
        # Predictions
        prob_lr = self.model_lr.predict_proba(patient_scaled)[0][1]
        prob_rf = self.model_rf.predict_proba(patient_df)[0][1]
        prob_svm = self.model_svm.predict_proba(patient_scaled)[0][1]
        
        avg_prob = (prob_lr + prob_rf + prob_svm) / 3
        
        # Risk categorization
        if avg_prob >= 0.7:
            risk_level = "High"
            recommendation = "Immediate medical consultation recommended"
        elif avg_prob >= 0.4:
            risk_level = "Medium"
            recommendation = "Regular monitoring and lifestyle changes advised"
        else:
            risk_level = "Low"
            recommendation = "Maintain healthy lifestyle and regular checkups"
        
        return {
            'logistic_regression_prob': prob_lr,
            'random_forest_prob': prob_rf,
            'svm_prob': prob_svm,
            'average_probability': avg_prob,
            'risk_level': risk_level,
            'recommendation': recommendation
        }

def main():
    """Main function to run the diabetes predictor"""
    print("🏥 Diabetes Prediction System")
    print("Developed by: Nitish\n")
    
    # Initialize predictor
    predictor = DiabetesPredictor()
    
    # Generate sample data
    print("📊 Generating sample medical data...")
    data = predictor.generate_sample_data(1000)
    print(f"✅ Generated {len(data)} patient records\n")
    
    # Display sample data
    print("Sample Data:")
    print(data.head())
    print(f"\nOutcome Distribution:")
    print(data['outcome'].value_counts())
    print(f"Diabetes Rate: {data['outcome'].mean():.2%}")
    
    # Prepare data
    X, y = predictor.prepare_data(data)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\n📈 Training set: {len(X_train)} patients")
    print(f"📊 Test set: {len(X_test)} patients")
    
    # Train models
    print("\n🚀 Training models...")
    predictor.train(X_train, y_train)
    
    # Evaluate models
    results = predictor.evaluate(X_test, y_test)
    
    # Predict for sample patients
    print("\n" + "="*70)
    print("SAMPLE PATIENT PREDICTIONS")
    print("="*70)
    
    sample_patients = [
        {
            "name": "High Risk Patient",
            "pregnancies": 6,
            "glucose": 180,
            "blood_pressure": 95,
            "skin_thickness": 45,
            "insulin": 350,
            "bmi": 35.5,
            "diabetes_pedigree": 1.8,
            "age": 55
        },
        {
            "name": "Low Risk Patient",
            "pregnancies": 2,
            "glucose": 90,
            "blood_pressure": 70,
            "skin_thickness": 25,
            "insulin": 80,
            "bmi": 22.0,
            "diabetes_pedigree": 0.35,
            "age": 30
        },
        {
            "name": "Medium Risk Patient",
            "pregnancies": 3,
            "glucose": 135,
            "blood_pressure": 85,
            "skin_thickness": 35,
            "insulin": 150,
            "bmi": 28.5,
            "diabetes_pedigree": 0.85,
            "age": 42
        }
    ]
    
    for patient in sample_patients:
        patient_data = {k: v for k, v in patient.items() if k != 'name'}
        prediction = predictor.predict(patient_data)
        
        print(f"\n👤 {patient['name']}:")
        print(f"   Glucose: {patient['glucose']} mg/dL, BMI: {patient['bmi']:.1f}, Age: {patient['age']}")
        print(f"   Diabetes Probability (LR): {prediction['logistic_regression_prob']:.2%}")
        print(f"   Diabetes Probability (RF): {prediction['random_forest_prob']:.2%}")
        print(f"   Diabetes Probability (SVM): {prediction['svm_prob']:.2%}")
        print(f"   🎯 Average Probability: {prediction['average_probability']:.2%}")
        print(f"   ⚠️  Risk Level: {prediction['risk_level']}")
        print(f"   💡 Recommendation: {prediction['recommendation']}")
    
    print("\n" + "="*70)
    print("⚠️  Note: This is a demonstration system. For actual medical diagnosis,")
    print("    please consult qualified healthcare professionals.")
    print("="*70)
    print("✅ Diabetes Predictor Demo Completed!")
    print("="*70)

if __name__ == "__main__":
    main()

