"""
Image Classifier
Developed by: Nitish
Description: Classifies images using Convolutional Neural Networks
Note: This is a simplified version that works with synthetic data
"""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

# Try to import TensorFlow, if not available, use sklearn as fallback
try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers
    TENSORFLOW_AVAILABLE = True
except ImportError:
    TENSORFLOW_AVAILABLE = False
    from sklearn.neural_network import MLPClassifier
    from sklearn.preprocessing import StandardScaler

class ImageClassifier:
    """Image Classification System"""
    
    def __init__(self, use_tensorflow=True):
        self.use_tensorflow = use_tensorflow and TENSORFLOW_AVAILABLE
        self.label_encoder = LabelEncoder()
        if not self.use_tensorflow:
            self.scaler = StandardScaler()
            self.model = MLPClassifier(hidden_layer_sizes=(128, 64), 
                                     max_iter=500, 
                                     random_state=42)
        else:
            self.model = None
        
    def generate_synthetic_images(self, n_samples=1000, image_size=(32, 32), n_classes=3):
        """Generate synthetic image data for demonstration"""
        np.random.seed(42)
        
        # Class names
        class_names = ['cat', 'dog', 'bird'][:n_classes]
        
        X = []
        y = []
        
        for class_idx, class_name in enumerate(class_names):
            for _ in range(n_samples // n_classes):
                # Generate synthetic image patterns
                if class_name == 'cat':
                    # Create patterns that look like cat features
                    image = np.random.rand(*image_size)
                    image[10:15, 10:20] = 0.8  # Eyes
                    image[18:22, 8:22] = 0.7  # Mouth
                    image[5:8, 12:18] = 0.9   # Ears
                elif class_name == 'dog':
                    # Create patterns that look like dog features
                    image = np.random.rand(*image_size)
                    image[10:15, 10:20] = 0.8  # Eyes
                    image[18:22, 8:22] = 0.6  # Mouth
                    image[5:8, 10:20] = 0.85  # Ears
                else:  # bird
                    # Create patterns that look like bird features
                    image = np.random.rand(*image_size)
                    image[8:12, 12:20] = 0.8  # Eyes
                    image[15:18, 12:20] = 0.7  # Beak
                    image[2:6, 14:18] = 0.9    # Feather
                
                # Add noise
                image += np.random.normal(0, 0.1, image_size)
                image = np.clip(image, 0, 1)
                
                # Flatten for sklearn, or keep shape for CNN
                if self.use_tensorflow:
                    X.append(image)
                else:
                    X.append(image.flatten())
                
                y.append(class_name)
        
        X = np.array(X)
        y = np.array(y)
        
        # Shuffle
        indices = np.random.permutation(len(X))
        X = X[indices]
        y = y[indices]
        
        return X, y, class_names
    
    def build_cnn_model(self, input_shape, num_classes):
        """Build a simple CNN model"""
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
            # Encode labels
            y_train_encoded = self.label_encoder.fit_transform(y_train)
            
            # Reshape for CNN (add channel dimension)
            if len(X_train.shape) == 3:
                X_train = X_train.reshape(X_train.shape[0], 
                                        X_train.shape[1], 
                                        X_train.shape[2], 1)
            
            input_shape = (X_train.shape[1], X_train.shape[2], 1)
            num_classes = len(self.label_encoder.classes_)
            
            self.model = self.build_cnn_model(input_shape, num_classes)
            
            if X_val is not None and y_val is not None:
                y_val_encoded = self.label_encoder.transform(y_val)
                if len(X_val.shape) == 3:
                    X_val = X_val.reshape(X_val.shape[0], 
                                         X_val.shape[1], 
                                         X_val.shape[2], 1)
                
                history = self.model.fit(X_train, y_train_encoded,
                                        epochs=10,
                                        batch_size=32,
                                        validation_data=(X_val, y_val_encoded),
                                        verbose=0)
            else:
                history = self.model.fit(X_train, y_train_encoded,
                                        epochs=10,
                                        batch_size=32,
                                        verbose=0)
            
            print("✅ CNN model trained successfully!")
            return history
        else:
            # Use sklearn MLP
            X_train_scaled = self.scaler.fit_transform(X_train)
            y_train_encoded = self.label_encoder.fit_transform(y_train)
            
            self.model.fit(X_train_scaled, y_train_encoded)
            print("✅ MLP model trained successfully!")
    
    def evaluate(self, X_test, y_test):
        """Evaluate the model"""
        if self.use_tensorflow:
            y_test_encoded = self.label_encoder.transform(y_test)
            
            if len(X_test.shape) == 3:
                X_test = X_test.reshape(X_test.shape[0], 
                                       X_test.shape[1], 
                                       X_test.shape[2], 1)
            
            y_pred_proba = self.model.predict(X_test, verbose=0)
            y_pred_encoded = np.argmax(y_pred_proba, axis=1)
            y_pred = self.label_encoder.inverse_transform(y_pred_encoded)
            
            loss, accuracy = self.model.evaluate(X_test, y_test_encoded, verbose=0)
            
            print(f"\n📊 Model Accuracy: {accuracy:.4f}")
            print(f"📊 Model Loss: {loss:.4f}")
            
        else:
            X_test_scaled = self.scaler.transform(X_test)
            y_test_encoded = self.label_encoder.transform(y_test)
            
            y_pred_encoded = self.model.predict(X_test_scaled)
            y_pred = self.label_encoder.inverse_transform(y_pred_encoded)
            
            accuracy = accuracy_score(y_test, y_pred)
            print(f"\n📊 Model Accuracy: {accuracy:.4f}")
        
        print("\nClassification Report:")
        print(classification_report(y_test, y_pred))
        
        return accuracy
    
    def predict(self, image):
        """Predict class for a single image"""
        if self.use_tensorflow:
            if len(image.shape) == 2:
                image = image.reshape(1, image.shape[0], image.shape[1], 1)
            elif len(image.shape) == 3 and image.shape[2] != 1:
                image = image.reshape(1, image.shape[0], image.shape[1], 1)
            
            predictions = self.model.predict(image, verbose=0)
            class_idx = np.argmax(predictions[0])
            confidence = predictions[0][class_idx]
            class_name = self.label_encoder.inverse_transform([class_idx])[0]
            
            return {
                'class': class_name,
                'confidence': float(confidence),
                'all_predictions': {
                    self.label_encoder.inverse_transform([i])[0]: float(predictions[0][i])
                    for i in range(len(predictions[0]))
                }
            }
        else:
            image_flat = image.flatten().reshape(1, -1)
            image_scaled = self.scaler.transform(image_flat)
            
            predictions = self.model.predict_proba(image_scaled)
            class_idx = np.argmax(predictions[0])
            confidence = predictions[0][class_idx]
            class_name = self.label_encoder.inverse_transform([class_idx])[0]
            
            return {
                'class': class_name,
                'confidence': float(confidence),
                'all_predictions': {
                    self.label_encoder.inverse_transform([i])[0]: float(predictions[0][i])
                    for i in range(len(predictions[0]))
                }
            }

def main():
    """Main function to run the image classifier"""
    print("🖼️  Image Classifier")
    print("Developed by: Nitish\n")
    
    # Check TensorFlow availability
    if TENSORFLOW_AVAILABLE:
        print("✅ TensorFlow/Keras available - Using CNN")
        use_tf = True
    else:
        print("⚠️  TensorFlow not available - Using sklearn MLP (less accurate)")
        print("   Install TensorFlow for better results: pip install tensorflow")
        use_tf = False
    
    # Initialize classifier
    classifier = ImageClassifier(use_tensorflow=use_tf)
    
    # Generate synthetic image data
    print("\n📊 Generating synthetic image data...")
    X, y, class_names = classifier.generate_synthetic_images(n_samples=900, n_classes=3)
    print(f"✅ Generated {len(X)} images")
    print(f"   Classes: {', '.join(class_names)}")
    print(f"   Image size: {X[0].shape}")
    
    # Display class distribution
    unique, counts = np.unique(y, return_counts=True)
    print(f"\nClass Distribution:")
    for cls, count in zip(unique, counts):
        print(f"   {cls}: {count}")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    X_train, X_val, y_train, y_val = train_test_split(
        X_train, y_train, test_size=0.2, random_state=42, stratify=y_train
    )
    
    print(f"\n📈 Training set: {len(X_train)} images")
    print(f"📊 Validation set: {len(X_val)} images")
    print(f"📊 Test set: {len(X_test)} images")
    
    # Train model
    print("\n🚀 Training model...")
    classifier.train(X_train, y_train, X_val, y_val)
    
    # Evaluate model
    print("\n📊 Evaluating model...")
    accuracy = classifier.evaluate(X_test, y_test)
    
    # Test on sample images
    print("\n" + "="*70)
    print("SAMPLE IMAGE PREDICTIONS")
    print("="*70)
    
    # Select random test images
    n_samples = min(5, len(X_test))
    sample_indices = np.random.choice(len(X_test), n_samples, replace=False)
    
    for idx in sample_indices:
        image = X_test[idx]
        true_label = y_test[idx]
        prediction = classifier.predict(image)
        
        print(f"\n🖼️  True Label: {true_label}")
        print(f"   Predicted: {prediction['class']} (Confidence: {prediction['confidence']:.2%})")
        print(f"   All Predictions:")
        for cls, prob in prediction['all_predictions'].items():
            marker = "✓" if cls == prediction['class'] else " "
            print(f"      {marker} {cls}: {prob:.2%}")
    
    print("\n" + "="*70)
    print("✅ Image Classifier Demo Completed!")
    print("="*70)
    print("\n💡 Note: This uses synthetic data. For real image classification,")
    print("   use datasets like CIFAR-10, MNIST, or your custom image dataset.")

if __name__ == "__main__":
    main()

