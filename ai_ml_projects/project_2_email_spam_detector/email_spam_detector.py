"""
Email Spam Detector
Developed by: Nitish
Description: Classifies emails as spam or ham using NLP and ML
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

class EmailSpamDetector:
    """Email Spam Detection System"""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=5000, stop_words='english')
        self.model_nb = MultinomialNB()
        self.model_svm = SVC(kernel='linear', random_state=42)
        self.model_lr = LogisticRegression(random_state=42, max_iter=1000)
        
    def generate_sample_data(self, n_samples=1000):
        """Generate sample email data"""
        np.random.seed(42)
        
        # Sample spam messages
        spam_templates = [
            "Congratulations! You've won {}! Click here to claim your prize!",
            "Limited time offer! Buy now and get {}% off! Don't miss out!",
            "Free money! Transfer {} dollars to your account instantly!",
            "URGENT: Your account will be closed! Verify now at {}",
            "You are the lucky winner! Claim your {} prize now!",
            "Act now! Special discount of {}% for you only!",
            "Your payment of {} has been processed. Click to verify.",
            "Claim your free {} gift card worth {} dollars!",
        ]
        
        # Sample ham (legitimate) messages
        ham_templates = [
            "Hi, just wanted to check in about our meeting tomorrow at {}.",
            "Thank you for your email. I'll get back to you by {}.",
            "Could you please send the documents related to {}?",
            "The report on {} is ready for review.",
            "Let's schedule a call to discuss {} project next week.",
            "I've attached the files you requested about {}.",
            "The team meeting is scheduled for {} at {}.",
            "Following up on our conversation about {}.",
        ]
        
        emails = []
        labels = []
        
        # Generate spam emails
        for _ in range(n_samples // 2):
            template = np.random.choice(spam_templates)
            email = template.format(
                np.random.choice(["$1000", "$5000", "$10000", "50", "75", "90"]),
                np.random.choice(["30", "50", "70", "website.com", "link.com"])
            )
            emails.append(email)
            labels.append(1)  # 1 = spam
        
        # Generate ham emails
        for _ in range(n_samples // 2):
            template = np.random.choice(ham_templates)
            email = template.format(
                np.random.choice(["10 AM", "2 PM", "Monday", "Wednesday"]),
                np.random.choice(["Monday", "Friday", "this week", "next week"]),
                np.random.choice(["the project", "the proposal", "Q4 results"])
            )
            emails.append(email)
            labels.append(0)  # 0 = ham
        
        # Shuffle
        indices = np.random.permutation(len(emails))
        emails = [emails[i] for i in indices]
        labels = [labels[i] for i in indices]
        
        return pd.DataFrame({'email': emails, 'label': labels})
    
    def train(self, X_train, y_train):
        """Train all models"""
        # Vectorize text
        X_train_vectorized = self.vectorizer.fit_transform(X_train)
        
        # Train models
        self.model_nb.fit(X_train_vectorized, y_train)
        self.model_svm.fit(X_train_vectorized, y_train)
        self.model_lr.fit(X_train_vectorized, y_train)
        
        print("✅ All models trained successfully!")
    
    def evaluate(self, X_test, y_test):
        """Evaluate all models"""
        X_test_vectorized = self.vectorizer.transform(X_test)
        
        models = {
            'Naive Bayes': self.model_nb,
            'SVM': self.model_svm,
            'Logistic Regression': self.model_lr
        }
        
        results = {}
        
        print("\n" + "="*70)
        print("MODEL EVALUATION RESULTS")
        print("="*70)
        
        for name, model in models.items():
            y_pred = model.predict(X_test_vectorized)
            
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred)
            recall = recall_score(y_test, y_pred)
            f1 = f1_score(y_test, y_pred)
            cm = confusion_matrix(y_test, y_pred)
            
            results[name] = {
                'accuracy': accuracy,
                'precision': precision,
                'recall': recall,
                'f1': f1,
                'confusion_matrix': cm
            }
            
            print(f"\n📊 {name}:")
            print(f"   Accuracy:  {accuracy:.4f}")
            print(f"   Precision: {precision:.4f}")
            print(f"   Recall:    {recall:.4f}")
            print(f"   F1 Score:  {f1:.4f}")
            print(f"   Confusion Matrix:")
            print(f"   {cm}")
        
        print("="*70)
        
        return results
    
    def predict(self, email):
        """Predict if email is spam"""
        email_vectorized = self.vectorizer.transform([email])
        
        prediction_nb = self.model_nb.predict(email_vectorized)[0]
        prediction_svm = self.model_svm.predict(email_vectorized)[0]
        prediction_lr = self.model_lr.predict(email_vectorized)[0]
        
        predictions = [prediction_nb, prediction_svm, prediction_lr]
        majority_vote = 1 if sum(predictions) >= 2 else 0
        
        return {
            'naive_bayes': 'Spam' if prediction_nb == 1 else 'Ham',
            'svm': 'Spam' if prediction_svm == 1 else 'Ham',
            'logistic_regression': 'Spam' if prediction_lr == 1 else 'Ham',
            'majority_vote': 'Spam' if majority_vote == 1 else 'Ham'
        }

def main():
    """Main function to run the email spam detector"""
    print("📧 Email Spam Detector")
    print("Developed by: Nitish\n")
    
    # Initialize detector
    detector = EmailSpamDetector()
    
    # Generate sample data
    print("📊 Generating sample email data...")
    data = detector.generate_sample_data(1000)
    print(f"✅ Generated {len(data)} emails\n")
    
    # Display sample data
    print("Sample Emails:")
    print(data.head(10))
    print(f"\nLabel Distribution:")
    print(data['label'].value_counts())
    
    # Split data
    X = data['email']
    y = data['label']
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\n📈 Training set: {len(X_train)} emails")
    print(f"📊 Test set: {len(X_test)} emails")
    
    # Train models
    print("\n🚀 Training models...")
    detector.train(X_train, y_train)
    
    # Evaluate models
    results = detector.evaluate(X_test, y_test)
    
    # Test on sample emails
    print("\n" + "="*70)
    print("SAMPLE EMAIL CLASSIFICATIONS")
    print("="*70)
    
    test_emails = [
        "Congratulations! You've won $10000! Click here to claim your prize!",
        "Hi, just wanted to check in about our meeting tomorrow at 10 AM.",
        "Free money! Transfer $5000 to your account instantly!",
        "Thank you for your email. I'll get back to you by Friday.",
        "URGENT: Your account will be closed! Verify now at link.com",
        "Could you please send the documents related to the project?",
    ]
    
    for email in test_emails:
        prediction = detector.predict(email)
        
        print(f"\n📧 Email: {email[:60]}...")
        print(f"   Naive Bayes:      {prediction['naive_bayes']}")
        print(f"   SVM:              {prediction['svm']}")
        print(f"   Logistic Reg:     {prediction['logistic_regression']}")
        print(f"   🎯 Final Decision: {prediction['majority_vote']}")
    
    print("\n" + "="*70)
    print("✅ Email Spam Detector Demo Completed!")
    print("="*70)

if __name__ == "__main__":
    main()

