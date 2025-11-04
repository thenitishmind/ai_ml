"""
Handwritten Digit Recognition
Developed by: Nitish
Description: Recognizes handwritten digits using CNN
Note: Uses synthetic MNIST-like data for demonstration
"""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

# Try to import TensorFlow
try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers
    TENSORFLOW_AVAILABLE = True
except ImportError:
    TENSORFLOW_AVAILABLE = False
    from sklearn.neural_network import MLPClassifier
    from sklearn.preprocessing import StandardScaler

class DigitRecognizer:
    """Handwritten Digit Recognition System"""
    
    def __init__(self, use_tensorflow=True):
        self.use_tensorflow = use_tensorflow and TENSORFLOW_AVAILABLE
        if not self.use_tensorflow:
            self.scaler = StandardScaler()
            self.model = MLPClassifier(hidden_layer_sizes=(256, 128), 
                                     max_iter=500, 
                                     random_state=42)
        else:
            self.model = None
    
    def generate_mnist_like_data(self, n_samples=5000):
        """Generate synthetic MNIST-like digit data"""
        np.random.seed(42)
        
        images = []
        labels = []
        
        for digit in range(10):
            for _ in range(n_samples // 10):
                # Create 28x28 image (MNIST size)
                image = np.zeros((28, 28))
                
                # Draw digit patterns
                if digit == 0:
                    # Circle/oval shape
                    center_y, center_x = 14, 14
                    for y in range(28):
                        for x in range(28):
                            dist = np.sqrt((y - center_y)**2 + (x - center_x)**2)
                            if 8 <= dist <= 10:
                                image[y, x] = 1.0
                elif digit == 1:
                    # Vertical line
                    image[6:22, 13:15] = 1.0
                elif digit == 2:
                    # Two curve pattern
                    for y in range(7, 14):
                        x = int(10 + 6 * np.sin(np.pi * (y - 7) / 7))
                        if 0 <= x < 28:
                            image[y, x:x+3] = 1.0
                    for y in range(14, 21):
                        x = int(18 - 6 * np.sin(np.pi * (y - 14) / 7))
                        if 0 <= x < 28:
                            image[y, x:x+3] = 1.0
                elif digit == 3:
                    # Two curves right side
                    for y in range(7, 14):
                        x = int(18 - 4 * np.sin(np.pi * (y - 7) / 7))
                        if 0 <= x < 28:
                            image[y, x:x+3] = 1.0
                    for y in range(14, 21):
                        x = int(18 - 4 * np.sin(np.pi * (y - 14) / 7))
                        if 0 <= x < 28:
                            image[y, x:x+3] = 1.0
                elif digit == 4:
                    # L shape
                    image[6:15, 13:16] = 1.0
                    image[12:15, 8:16] = 1.0
                elif digit == 5:
                    # Horizontal line + curve
                    image[7:10, 8:18] = 1.0
                    image[7:15, 8:11] = 1.0
                    for y in range(14, 21):
                        x = int(13 + 4 * np.sin(np.pi * (y - 14) / 7))
                        if 0 <= x < 28:
                            image[y, x:x+3] = 1.0
                elif digit == 6:
                    # Circle with tail
                    center_y, center_x = 17, 14
                    for y in range(28):
                        for x in range(28):
                            dist = np.sqrt((y - center_y)**2 + (x - center_x)**2)
                            if 8 <= dist <= 10:
                                image[y, x] = 1.0
                    image[14:21, 8:11] = 1.0
                elif digit == 7:
                    # Diagonal line + horizontal
                    for i in range(8):
                        y = 7 + i
                        x = 8 + i * 2
                        if y < 28 and x < 28:
                            image[y, x:x+3] = 1.0
                    image[14:17, 8:18] = 1.0
                elif digit == 8:
                    # Two circles
                    for center_y in [11, 17]:
                        center_x = 14
                        for y in range(28):
                            for x in range(28):
                                dist = np.sqrt((y - center_y)**2 + (x - center_x)**2)
                                if 6 <= dist <= 8:
                                    image[y, x] = 1.0
                elif digit == 9:
                    # Inverted 6
                    center_y, center_x = 11, 14
                    for y in range(28):
                        for x in range(28):
                            dist = np.sqrt((y - center_y)**2 + (x - center_x)**2)
                            if 8 <= dist <= 10:
                                image[y, x] = 1.0
                    image[7:14, 8:11] = 1.0
                
                # Add noise
                noise = np.random.normal(0, 0.1, (28, 28))
                image = np.clip(image + noise, 0, 1)
                
                images.append(image)
                labels.append(digit)
        
        images = np.array(images)
        labels = np.array(labels)
        
        # Shuffle
        indices = np.random.permutation(len(images))
        images = images[indices]
        labels = labels[indices]
        
        return images, labels
    
    def build_cnn_model(self, input_shape, num_classes):
        """Build CNN model for digit recognition"""
        model = keras.Sequential([
            layers.Conv2D(32, (3, 3), activation='relu', input_shape=input_shape),
            layers.MaxPooling2D((2, 2)),
            layers.Conv2D(64, (3, 3), activation='relu'),
            layers.MaxPooling2D((2, 2)),
            layers.Conv2D(64, (3, 3), activation='relu'),
            layers.Flatten(),
            layers.Dense(64, activation='relu'),
            layers.Dropout(0.5),
            layers.Dense(num_classes, activation='softmax')
        ])
        
        model.compile(optimizer='adam',
                     loss='sparse_categorical_crossentropy',
                     metrics=['accuracy'])
        
        return model
    
    def train(self, X_train, y_train, X_val=None, y_val=None):
        """Train the model"""
        if self.use_tensorflow:
            # Reshape for CNN (add channel dimension)
            X_train_reshaped = X_train.reshape(X_train.shape[0], 28, 28, 1)
            
            input_shape = (28, 28, 1)
            num_classes = 10
            
            self.model = self.build_cnn_model(input_shape, num_classes)
            
            if X_val is not None:
                X_val_reshaped = X_val.reshape(X_val.shape[0], 28, 28, 1)
                history = self.model.fit(X_train_reshaped, y_train,
                                        epochs=10,
                                        batch_size=128,
                                        validation_data=(X_val_reshaped, y_val),
                                        verbose=0)
            else:
                history = self.model.fit(X_train_reshaped, y_train,
                                        epochs=10,
                                        batch_size=128,
                                        verbose=0)
            
            print("✅ CNN model trained successfully!")
            return history
        else:
            # Use sklearn MLP
            X_train_flat = X_train.reshape(X_train.shape[0], -1)
            X_train_scaled = self.scaler.fit_transform(X_train_flat)
            
            self.model.fit(X_train_scaled, y_train)
            print("✅ MLP model trained successfully!")
    
    def evaluate(self, X_test, y_test):
        """Evaluate the model"""
        if self.use_tensorflow:
            X_test_reshaped = X_test.reshape(X_test.shape[0], 28, 28, 1)
            
            y_pred_proba = self.model.predict(X_test_reshaped, verbose=0)
            y_pred = np.argmax(y_pred_proba, axis=1)
            
            loss, accuracy = self.model.evaluate(X_test_reshaped, y_test, verbose=0)
            
            print(f"\n📊 Model Accuracy: {accuracy:.4f}")
            print(f"📊 Model Loss: {loss:.4f}")
        else:
            X_test_flat = X_test.reshape(X_test.shape[0], -1)
            X_test_scaled = self.scaler.transform(X_test_flat)
            
            y_pred = self.model.predict(X_test_scaled)
            accuracy = accuracy_score(y_test, y_pred)
            
            print(f"\n📊 Model Accuracy: {accuracy:.4f}")
        
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred))
        
        return accuracy
    
    def predict(self, image):
        """Predict digit for a single image"""
        if self.use_tensorflow:
            if len(image.shape) == 2:
                image = image.reshape(1, 28, 28, 1)
            elif len(image.shape) == 3:
                image = image.reshape(1, 28, 28, 1)
            
            predictions = self.model.predict(image, verbose=0)
            digit = np.argmax(predictions[0])
            confidence = predictions[0][digit]
            
            return {
                'digit': int(digit),
                'confidence': float(confidence),
                'all_predictions': {
                    i: float(predictions[0][i]) for i in range(10)
                }
            }
        else:
            image_flat = image.flatten().reshape(1, -1)
            image_scaled = self.scaler.transform(image_flat)
            
            predictions = self.model.predict_proba(image_flat)
            digit = np.argmax(predictions[0])
            confidence = predictions[0][digit]
            
            return {
                'digit': int(digit),
                'confidence': float(confidence),
                'all_predictions': {
                    i: float(predictions[0][i]) for i in range(10)
                }
            }

def main():
    """Main function to run the digit recognizer"""
    print("🔢 Handwritten Digit Recognition")
    print("Developed by: Nitish\n")
    
    if TENSORFLOW_AVAILABLE:
        print("✅ TensorFlow/Keras available - Using CNN")
        use_tf = True
    else:
        print("⚠️  TensorFlow not available - Using sklearn MLP")
        print("   Install TensorFlow for better results: pip install tensorflow")
        use_tf = False
    
    # Initialize recognizer
    recognizer = DigitRecognizer(use_tensorflow=use_tf)
    
    # Generate MNIST-like data
    print("\n📊 Generating synthetic MNIST-like digit data...")
    images, labels = recognizer.generate_mnist_like_data(n_samples=5000)
    print(f"✅ Generated {len(images)} digit images")
    print(f"   Image shape: {images[0].shape}")
    print(f"   Classes: 0-9")
    
    # Display class distribution
    unique, counts = np.unique(labels, return_counts=True)
    print(f"\nClass Distribution:")
    for digit, count in zip(unique, counts):
        print(f"   Digit {digit}: {count} images")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        images, labels, test_size=0.2, random_state=42, stratify=labels
    )
    
    X_train, X_val, y_train, y_val = train_test_split(
        X_train, y_train, test_size=0.2, random_state=42, stratify=y_train
    )
    
    print(f"\n📈 Training set: {len(X_train)} images")
    print(f"📊 Validation set: {len(X_val)} images")
    print(f"📊 Test set: {len(X_test)} images")
    
    # Train model
    print("\n🚀 Training model...")
    recognizer.train(X_train, y_train, X_val, y_val)
    
    # Evaluate model
    print("\n📊 Evaluating model...")
    accuracy = recognizer.evaluate(X_test, y_test)
    
    # Test on sample images
    print("\n" + "="*70)
    print("SAMPLE DIGIT PREDICTIONS")
    print("="*70)
    
    # Select one sample from each digit class
    n_samples = 10
    sample_indices = []
    for digit in range(10):
        digit_indices = np.where(y_test == digit)[0]
        if len(digit_indices) > 0:
            sample_indices.append(np.random.choice(digit_indices))
    
    print("\n🔍 Predicting on test samples:")
    for idx in sample_indices[:n_samples]:
        image = X_test[idx]
        true_label = y_test[idx]
        prediction = recognizer.predict(image)
        
        print(f"\n   True Digit: {true_label}")
        print(f"   Predicted: {prediction['digit']} (Confidence: {prediction['confidence']:.2%})")
        print(f"   Top 3 Predictions:")
        sorted_preds = sorted(prediction['all_predictions'].items(), 
                            key=lambda x: x[1], reverse=True)[:3]
        for digit, prob in sorted_preds:
            marker = "✓" if digit == prediction['digit'] else " "
            print(f"      {marker} {digit}: {prob:.2%}")
    
    print("\n" + "="*70)
    print("✅ Handwritten Digit Recognition Demo Completed!")
    print("="*70)
    print("\n💡 Note: This uses synthetic data. For production, use the actual")
    print("   MNIST dataset: from tensorflow.keras.datasets import mnist")

if __name__ == "__main__":
    main()

