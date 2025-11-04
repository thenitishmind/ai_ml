"""
Sentiment Analysis Tool
Developed by: Nitish
Description: Analyzes sentiment of text using NLP and ML
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

class SentimentAnalyzer:
    """Sentiment Analysis System"""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=5000, stop_words='english')
        self.model_nb = MultinomialNB()
        self.model_svm = SVC(kernel='linear', random_state=42)
        self.model_lr = LogisticRegression(random_state=42, max_iter=1000)
        
    def generate_sample_data(self, n_samples=1500):
        """Generate sample sentiment data"""
        np.random.seed(42)
        
        # Positive sentences
        positive_templates = [
            "I love this product! It's amazing and works perfectly.",
            "This is the best service I've ever received. Highly recommend!",
            "Fantastic experience! Couldn't be happier with the results.",
            "Excellent quality and great customer support. Very satisfied!",
            "Outstanding product! Exceeded all my expectations.",
            "Wonderful experience! Will definitely use again.",
            "Perfect solution for my needs. Very impressed!",
            "Great value for money. Highly satisfied customer.",
            "This is exactly what I needed. Very happy with purchase!",
            "Amazing features and excellent performance. Love it!"
        ]
        
        # Negative sentences
        negative_templates = [
            "Terrible product. Waste of money. Do not recommend.",
            "Very disappointed with the quality. Poor customer service.",
            "This is horrible. Doesn't work as advertised.",
            "Bad experience overall. Would not buy again.",
            "Low quality product. Not worth the price.",
            "Terrible service and poor support. Very unsatisfied.",
            "This product failed to meet expectations. Regret buying.",
            "Worst purchase ever. Complete waste of time and money.",
            "Poor quality and bad design. Not recommended.",
            "Very disappointed. Does not work properly at all."
        ]
        
        # Neutral sentences
        neutral_templates = [
            "The product arrived on time as expected.",
            "It serves its purpose adequately.",
            "The item is functional and meets basic requirements.",
            "Standard quality product with average performance.",
            "The service was okay, nothing special.",
            "This is a regular product with standard features.",
            "It works fine for basic use cases.",
            "Average product with decent functionality.",
            "The item is acceptable but could be better.",
            "Moderate quality with standard performance."
        ]
        
        texts = []
        labels = []
        
        # Generate positive samples
        for _ in range(n_samples // 3):
            text = np.random.choice(positive_templates)
            texts.append(text)
            labels.append(1)  # Positive
        
        # Generate negative samples
        for _ in range(n_samples // 3):
            text = np.random.choice(negative_templates)
            texts.append(text)
            labels.append(-1)  # Negative
        
        # Generate neutral samples
        for _ in range(n_samples // 3):
            text = np.random.choice(neutral_templates)
            texts.append(text)
            labels.append(0)  # Neutral
        
        # Shuffle
        indices = np.random.permutation(len(texts))
        texts = [texts[i] for i in indices]
        labels = [labels[i] for i in indices]
        
        return pd.DataFrame({'text': texts, 'sentiment': labels})
    
    def train(self, X_train, y_train):
        """Train all models"""
        X_train_vectorized = self.vectorizer.fit_transform(X_train)
        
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
            
            results[name] = {
                'accuracy': accuracy,
                'predictions': y_pred
            }
            
            print(f"\n📊 {name}:")
            print(f"   Accuracy: {accuracy:.4f}")
            print(f"   Classification Report:")
            print(classification_report(y_test, y_pred, 
                  target_names=['Negative', 'Neutral', 'Positive'], 
                  zero_division=0))
        
        print("="*70)
        
        return results
    
    def predict(self, text):
        """Predict sentiment of text"""
        text_vectorized = self.vectorizer.transform([text])
        
        pred_nb = self.model_nb.predict(text_vectorized)[0]
        pred_svm = self.model_svm.predict(text_vectorized)[0]
        pred_lr = self.model_lr.predict(text_vectorized)[0]
        
        # Get probabilities
        prob_nb = self.model_nb.predict_proba(text_vectorized)[0]
        prob_svm = self.model_svm.decision_function(text_vectorized)[0]
        prob_lr = self.model_lr.predict_proba(text_vectorized)[0]
        
        # Average predictions
        predictions = [pred_nb, pred_svm, pred_lr]
        avg_pred = round(np.mean(predictions))
        
        sentiment_map = {-1: 'Negative', 0: 'Neutral', 1: 'Positive'}
        
        return {
            'naive_bayes': sentiment_map[pred_nb],
            'svm': sentiment_map[pred_svm],
            'logistic_regression': sentiment_map[pred_lr],
            'majority_vote': sentiment_map[avg_pred],
            'confidence': {
                'nb': max(prob_nb),
                'lr': max(prob_lr)
            }
        }

def main():
    """Main function to run the sentiment analyzer"""
    print("💬 Sentiment Analysis Tool")
    print("Developed by: Nitish\n")
    
    # Initialize analyzer
    analyzer = SentimentAnalyzer()
    
    # Generate sample data
    print("📊 Generating sample sentiment data...")
    data = analyzer.generate_sample_data(1500)
    print(f"✅ Generated {len(data)} text samples\n")
    
    # Display sample data
    print("Sample Data:")
    print(data.head(10))
    print(f"\nSentiment Distribution:")
    sentiment_counts = data['sentiment'].value_counts().sort_index()
    for sentiment, count in sentiment_counts.items():
        sentiment_name = {-1: 'Negative', 0: 'Neutral', 1: 'Positive'}[sentiment]
        print(f"   {sentiment_name}: {count}")
    
    # Split data
    X = data['text']
    y = data['sentiment']
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\n📈 Training set: {len(X_train)} samples")
    print(f"📊 Test set: {len(X_test)} samples")
    
    # Train models
    print("\n🚀 Training models...")
    analyzer.train(X_train, y_train)
    
    # Evaluate models
    results = analyzer.evaluate(X_test, y_test)
    
    # Test on sample texts
    print("\n" + "="*70)
    print("SAMPLE SENTIMENT ANALYSIS")
    print("="*70)
    
    test_texts = [
        "I absolutely love this product! It's amazing!",
        "This is terrible. Worst purchase ever.",
        "The product arrived on time. It works fine.",
        "Excellent service! Highly recommend to everyone!",
        "Very disappointed with quality. Poor experience.",
        "It's okay, nothing special but serves the purpose.",
    ]
    
    for text in test_texts:
        prediction = analyzer.predict(text)
        
        print(f"\n📝 Text: \"{text}\"")
        print(f"   Naive Bayes:      {prediction['naive_bayes']}")
        print(f"   SVM:              {prediction['svm']}")
        print(f"   Logistic Reg:     {prediction['logistic_regression']}")
        print(f"   🎯 Final Sentiment: {prediction['majority_vote']}")
    
    print("\n" + "="*70)
    print("✅ Sentiment Analysis Demo Completed!")
    print("="*70)

if __name__ == "__main__":
    main()

