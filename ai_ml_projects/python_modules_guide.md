# 📚 Complete Python Modules Guide for AI/ML by Nitish

Comprehensive guide explaining all important Python libraries used in Machine Learning and Artificial Intelligence projects.

---

## 📋 Table of Contents

1. [Core Data Science Libraries](#core-data-science-libraries)
2. [Machine Learning Libraries](#machine-learning-libraries)
3. [Deep Learning Frameworks](#deep-learning-frameworks)
4. [NLP Libraries](#nlp-libraries)
5. [Computer Vision Libraries](#computer-vision-libraries)
6. [Data Visualization](#data-visualization)
7. [Utilities & Tools](#utilities--tools)
8. [Installation Guide](#installation-guide)

---

## Core Data Science Libraries

### 1. NumPy (Numerical Python)

**What it is:**
Fundamental library for numerical computations in Python. Provides N-dimensional array objects and functions for working with arrays.

**Why we use it:**
- **Fast computations:** Optimized C/C++ backend
- **Array operations:** Vectorized operations instead of loops
- **Mathematical functions:** Built-in math operations
- **Foundation:** Base for many other ML libraries

**Where to use:**
- Mathematical operations (matrix multiplication, linear algebra)
- Data preprocessing (reshaping arrays, normalization)
- Feature engineering (array manipulations)
- Neural network implementations (weight matrices)

**Example Use Cases:**
```python
import numpy as np

# Matrix operations
X = np.array([[1, 2], [3, 4]])
result = np.dot(X, X.T)  # Matrix multiplication

# Array manipulation
data = np.random.randn(1000, 10)  # Generate random data
normalized = (data - data.mean()) / data.std()  # Normalize

# Mathematical operations
mean = np.mean(data, axis=0)  # Column means
variance = np.var(data, axis=0)  # Column variances
```

**Key Features:**
- N-dimensional arrays
- Broadcasting (operations on different sized arrays)
- Universal functions (ufuncs)
- Linear algebra operations
- Random number generation

---

### 2. Pandas

**What it is:**
Powerful library for data manipulation and analysis. Provides DataFrame and Series objects for working with structured data.

**Why we use it:**
- **Data handling:** Easy reading/writing of CSV, Excel, JSON
- **Data cleaning:** Missing value handling, duplicates
- **Data transformation:** Filtering, grouping, merging
- **Time series:** Built-in time series functionality

**Where to use:**
- Loading datasets (CSV, Excel, databases)
- Data exploration and analysis
- Data cleaning and preprocessing
- Feature engineering
- Data aggregation and grouping

**Example Use Cases:**
```python
import pandas as pd

# Load data
df = pd.read_csv('data.csv')

# Data exploration
df.head()  # First 5 rows
df.info()  # Data types and missing values
df.describe()  # Statistical summary

# Data cleaning
df.dropna()  # Remove missing values
df.drop_duplicates()  # Remove duplicates

# Data transformation
df['new_feature'] = df['feature1'] * df['feature2']
filtered = df[df['age'] > 25]
grouped = df.groupby('category').mean()

# Save data
df.to_csv('cleaned_data.csv', index=False)
```

**Key Features:**
- DataFrame and Series objects
- Reading/writing multiple file formats
- Data alignment and merging
- Time series functionality
- Missing data handling

---

### 3. Matplotlib

**What it is:**
Primary plotting library for Python. Creates static, animated, and interactive visualizations.

**Why we use it:**
- **Visualization:** Plot data, results, model performance
- **Data exploration:** Understand data through plots
- **Model debugging:** Visualize model behavior
- **Presentation:** Create publication-quality figures

**Where to use:**
- Data distribution plots (histograms, box plots)
- Model performance visualization (accuracy curves, confusion matrices)
- Feature relationships (scatter plots, correlation heatmaps)
- Time series plots
- Loss function visualization during training

**Example Use Cases:**
```python
import matplotlib.pyplot as plt
import numpy as np

# Line plot
plt.plot([1, 2, 3, 4], [1, 4, 9, 16])
plt.xlabel('X axis')
plt.ylabel('Y axis')
plt.title('Line Plot')
plt.show()

# Scatter plot
x = np.random.randn(100)
y = np.random.randn(100)
plt.scatter(x, y, alpha=0.5)
plt.show()

# Histogram
data = np.random.normal(100, 15, 1000)
plt.hist(data, bins=30)
plt.show()

# Subplots
fig, axes = plt.subplots(2, 2)
axes[0, 0].plot([1, 2, 3])
axes[0, 1].scatter(x, y)
plt.show()
```

**Key Features:**
- Multiple plot types (line, scatter, bar, histogram, etc.)
- Subplot creation
- Customization (colors, labels, legends)
- Export to various formats (PNG, PDF, SVG)

---

### 4. Seaborn

**What it is:**
Statistical data visualization library built on Matplotlib. Provides high-level interface for attractive statistical graphics.

**Why we use it:**
- **Better aesthetics:** More attractive default styles
- **Statistical plots:** Built-in statistical visualizations
- **Easy to use:** Less code for complex plots
- **EDA:** Perfect for exploratory data analysis

**Where to use:**
- Correlation heatmaps
- Distribution comparisons
- Pair plots (multi-variate analysis)
- Statistical relationship plots
- Categorical data visualization

**Example Use Cases:**
```python
import seaborn as sns
import pandas as pd

# Load dataset
df = pd.read_csv('data.csv')

# Heatmap (correlation)
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')

# Pair plot
sns.pairplot(df, hue='target_column')

# Distribution plot
sns.distplot(df['feature'], kde=True)

# Box plot
sns.boxplot(x='category', y='value', data=df)

# Violin plot
sns.violinplot(x='category', y='value', data=df)
```

**Key Features:**
- Statistical plots
- Better default styling
- Integration with pandas
- Complex visualizations with less code

---

## Machine Learning Libraries

### 5. Scikit-learn

**What it is:**
Most popular machine learning library in Python. Provides tools for data mining and data analysis.

**Why we use it:**
- **Comprehensive:** Almost all ML algorithms included
- **Easy to use:** Consistent API across all models
- **Production ready:** Well-tested and optimized
- **Documentation:** Excellent documentation and examples

**Where to use:**
- Supervised learning (classification, regression)
- Unsupervised learning (clustering, dimensionality reduction)
- Model evaluation (cross-validation, metrics)
- Feature engineering (preprocessing, feature selection)
- Model selection (grid search, pipeline)

**Example Use Cases:**
```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report

# Load and split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Preprocessing
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train_scaled, y_train)

# Predict and evaluate
predictions = model.predict(X_test_scaled)
accuracy = accuracy_score(y_test, predictions)
print(classification_report(y_test, predictions))
```

**Key Components:**
- **Classification:** Logistic Regression, SVM, Random Forest, etc.
- **Regression:** Linear Regression, Ridge, Lasso, etc.
- **Clustering:** K-Means, DBSCAN, Hierarchical Clustering
- **Dimensionality Reduction:** PCA, t-SNE, Factor Analysis
- **Preprocessing:** Scaling, encoding, imputation
- **Model Selection:** Cross-validation, hyperparameter tuning

**Main Modules:**
- `sklearn.datasets`: Sample datasets
- `sklearn.preprocessing`: Data preprocessing
- `sklearn.model_selection`: Model selection and validation
- `sklearn.linear_model`: Linear models
- `sklearn.ensemble`: Ensemble methods
- `sklearn.metrics`: Evaluation metrics

---

### 6. XGBoost (Extreme Gradient Boosting)

**What it is:**
Optimized gradient boosting library. Provides parallel tree boosting for fast and accurate predictions.

**Why we use it:**
- **Performance:** Often best results in competitions
- **Speed:** Faster than other gradient boosting implementations
- **Flexibility:** Works on various data types
- **Production:** Used in production systems worldwide

**Where to use:**
- Classification problems (high accuracy needed)
- Regression problems
- Feature importance analysis
- Structured/tabular data
- When you need best possible accuracy

**Example Use Cases:**
```python
import xgboost as xgb
from sklearn.model_selection import train_test_split

# Prepare data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Create and train model
model = xgb.XGBClassifier(
    n_estimators=100,
    max_depth=5,
    learning_rate=0.1
)
model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

# Feature importance
importance = model.feature_importances_
```

**Key Features:**
- Gradient boosting framework
- Tree-based models
- Built-in regularization
- Handles missing values
- Feature importance calculation

---

### 7. LightGBM

**What it is:**
Gradient boosting framework by Microsoft. Faster training speed and lower memory usage than XGBoost.

**Why we use it:**
- **Speed:** Faster training than XGBoost
- **Memory:** Lower memory consumption
- **Accuracy:** Often comparable or better accuracy
- **Large datasets:** Handles large datasets efficiently

**Where to use:**
- Large datasets (millions of rows)
- When training speed is important
- Gradient boosting applications
- Feature importance analysis
- Competitions (often outperforms XGBoost)

**Example Use Cases:**
```python
import lightgbm as lgb

# Create dataset
train_data = lgb.Dataset(X_train, label=y_train)

# Parameters
params = {
    'objective': 'binary',
    'metric': 'binary_logloss',
    'boosting_type': 'gbdt',
    'num_leaves': 31,
    'learning_rate': 0.05
}

# Train
model = lgb.train(params, train_data, num_boost_round=100)

# Predict
predictions = model.predict(X_test)
```

**Key Features:**
- Gradient boosting
- Leaf-wise tree growth
- GPU support
- Categorical feature handling
- Fast training and inference

---

## Deep Learning Frameworks

### 8. TensorFlow

**What it is:**
Open-source deep learning framework by Google. Most popular framework for building and training neural networks.

**Why we use it:**
- **Comprehensive:** End-to-end ML platform
- **Production:** Production-ready deployment (TensorFlow Serving)
- **Community:** Large community and ecosystem
- **Research:** Used by researchers and industry
- **Flexibility:** Both high-level and low-level APIs

**Where to use:**
- Deep neural networks (CNNs, RNNs, LSTMs)
- Complex ML models
- Production deployments
- Research and experimentation
- Transfer learning

**Example Use Cases:**
```python
import tensorflow as tf
from tensorflow import keras

# Build model
model = keras.Sequential([
    keras.layers.Dense(128, activation='relu', input_shape=(784,)),
    keras.layers.Dropout(0.2),
    keras.layers.Dense(10, activation='softmax')
])

# Compile
model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# Train
model.fit(X_train, y_train, epochs=10, validation_split=0.2)

# Evaluate
test_loss, test_acc = model.evaluate(X_test, y_test)
```

**Key Features:**
- Keras API (high-level)
- TensorFlow API (low-level)
- TensorBoard (visualization)
- TensorFlow Lite (mobile)
- TensorFlow.js (JavaScript)

**Main Components:**
- `tf.keras`: High-level API
- `tf.data`: Data pipeline
- `tf.estimator`: High-level estimator API
- `tf.lite`: Mobile deployment

---

### 9. Keras

**What it is:**
High-level neural network API. Originally independent, now integrated into TensorFlow.

**Why we use it:**
- **Simple:** Easy to use and beginner-friendly
- **Fast prototyping:** Quick model building
- **Modular:** Easy to combine components
- **Extensible:** Custom layers and functions

**Where to use:**
- Quick prototyping
- Building neural networks
- Transfer learning
- When you need simplicity

**Example Use Cases:**
```python
from tensorflow import keras
from tensorflow.keras import layers

# Sequential model
model = keras.Sequential([
    layers.Dense(64, activation='relu', input_shape=(784,)),
    layers.Dense(32, activation='relu'),
    layers.Dense(10, activation='softmax')
])

# Functional API
inputs = keras.Input(shape=(784,))
x = layers.Dense(64, activation='relu')(inputs)
x = layers.Dense(32, activation='relu')(x)
outputs = layers.Dense(10, activation='softmax')(x)
model = keras.Model(inputs, outputs)
```

**Key Features:**
- Sequential and Functional APIs
- Pre-trained models
- Callbacks (early stopping, checkpoints)
- Model saving/loading
- Data generators

---

### 10. PyTorch

**What it is:**
Deep learning framework by Facebook. Popular in research for its dynamic computation graph.

**Why we use it:**
- **Research:** Preferred in academic research
- **Dynamic:** Dynamic computation graphs
- **Pythonic:** More Python-like syntax
- **Debugging:** Easier to debug
- **Flexibility:** More flexible for research

**Where to use:**
- Research and experimentation
- Custom architectures
- When you need flexibility
- Academic projects
- Prototyping complex models

**Example Use Cases:**
```python
import torch
import torch.nn as nn
import torch.optim as optim

# Define model
class Net(nn.Module):
    def __init__(self):
        super(Net, self).__init__()
        self.fc1 = nn.Linear(784, 128)
        self.fc2 = nn.Linear(128, 64)
        self.fc3 = nn.Linear(64, 10)
    
    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        x = self.fc3(x)
        return x

model = Net()
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# Training loop
for epoch in range(10):
    for data, target in train_loader:
        optimizer.zero_grad()
        output = model(data)
        loss = criterion(output, target)
        loss.backward()
        optimizer.step()
```

**Key Features:**
- Dynamic computation graphs
- Autograd (automatic differentiation)
- Tensor operations (like NumPy)
- CUDA support (GPU)
- TorchScript (deployment)

---

## NLP Libraries

### 11. NLTK (Natural Language Toolkit)

**What it is:**
Platform for building Python programs to work with human language data.

**Why we use it:**
- **Complete:** Comprehensive NLP toolkit
- **Educational:** Great for learning NLP
- **Text processing:** Tokenization, stemming, parsing
- **Datasets:** Access to many text datasets

**Where to use:**
- Text preprocessing
- Tokenization and stemming
- Part-of-speech tagging
- Named entity recognition
- Text classification
- Language detection

**Example Use Cases:**
```python
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# Download required data (first time)
nltk.download('punkt')
nltk.download('stopwords')

# Tokenization
text = "This is a sample sentence."
tokens = word_tokenize(text)
sentences = sent_tokenize(text)

# Stopwords removal
stop_words = set(stopwords.words('english'))
filtered_tokens = [w for w in tokens if w not in stop_words]

# Stemming
stemmer = PorterStemmer()
stems = [stemmer.stem(word) for word in tokens]
```

**Key Features:**
- Tokenization
- Stemming and lemmatization
- POS tagging
- NER (Named Entity Recognition)
- Sentiment analysis
- Text classification

---

### 12. spaCy

**What it is:**
Advanced NLP library with pre-trained models. Faster and production-ready compared to NLTK.

**Why we use it:**
- **Speed:** Faster than NLTK
- **Production:** Built for production use
- **Pre-trained models:** High-quality pre-trained models
- **Modern:** Modern approach to NLP

**Where to use:**
- Text preprocessing
- Named entity recognition
- Dependency parsing
- Text classification
- Production NLP applications

**Example Use Cases:**
```python
import spacy

# Load model
nlp = spacy.load("en_core_web_sm")

# Process text
doc = nlp("Apple is looking at buying U.K. startup for $1 billion")

# Extract entities
for ent in doc.ents:
    print(ent.text, ent.label_)

# Extract parts of speech
for token in doc:
    print(token.text, token.pos_, token.dep_)
```

**Key Features:**
- Fast tokenization
- Pre-trained word vectors
- Named entity recognition
- Dependency parsing
- Sentence segmentation
- Multi-language support

---

### 13. Transformers (Hugging Face)

**What it is:**
Library providing pre-trained transformer models (BERT, GPT, T5, etc.).

**Why we use it:**
- **Pre-trained models:** Access to state-of-the-art models
- **Easy to use:** Simple API for complex models
- **Multiple tasks:** Text classification, generation, translation
- **Community:** Large community and model hub

**Where to use:**
- Text classification
- Question answering
- Text generation
- Named entity recognition
- Sentiment analysis
- Machine translation

**Example Use Cases:**
```python
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification

# Zero-shot classification
classifier = pipeline("zero-shot-classification")
result = classifier(
    "This is a great movie!",
    candidate_labels=["positive", "negative"]
)

# Sentiment analysis
sentiment = pipeline("sentiment-analysis")
result = sentiment("I love this product!")

# Question answering
qa = pipeline("question-answering")
answer = qa(
    question="What is the capital of France?",
    context="France is a country. Paris is the capital."
)

# Text generation
generator = pipeline("text-generation", model="gpt2")
text = generator("The future of AI is", max_length=50)
```

**Key Features:**
- Pre-trained transformer models
- Easy-to-use pipelines
- Model fine-tuning
- Tokenization
- Multiple languages

---

## Computer Vision Libraries

### 14. OpenCV (cv2)

**What it is:**
Open-source computer vision and machine learning library. Comprehensive tools for image and video processing.

**Why we use it:**
- **Image processing:** Comprehensive image operations
- **Video processing:** Video capture and processing
- **Face detection:** Built-in face detection
- **Feature detection:** Edge detection, corners, etc.
- **Industry standard:** Widely used in industry

**Where to use:**
- Image preprocessing (resize, crop, rotate)
- Face detection and recognition
- Object detection
- Video processing
- Image filters and transformations
- Feature extraction

**Example Use Cases:**
```python
import cv2
import numpy as np

# Read image
img = cv2.imread('image.jpg')

# Resize
resized = cv2.resize(img, (224, 224))

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply filters
blurred = cv2.GaussianBlur(img, (5, 5), 0)
edges = cv2.Canny(img, 100, 200)

# Face detection
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
faces = face_cascade.detectMultiScale(gray, 1.1, 4)

# Save image
cv2.imwrite('output.jpg', processed_img)
```

**Key Features:**
- Image and video I/O
- Image processing
- Feature detection
- Object detection
- Camera calibration
- Machine learning integration

---

### 15. PIL/Pillow

**What it is:**
Python Imaging Library. Simple library for opening, manipulating, and saving images.

**Why we use it:**
- **Simple:** Easy image operations
- **Lightweight:** Lightweight compared to OpenCV
- **Basic operations:** Resize, crop, rotate, filters
- **Format support:** Many image formats

**Where to use:**
- Simple image preprocessing
- Image format conversion
- Basic image operations
- When you don't need advanced CV features

**Example Use Cases:**
```python
from PIL import Image, ImageFilter, ImageEnhance

# Open image
img = Image.open('image.jpg')

# Resize
img = img.resize((224, 224))

# Rotate
img = img.rotate(45)

# Apply filters
blurred = img.filter(ImageFilter.BLUR)
sharpened = img.filter(ImageFilter.SHARPEN)

# Enhance
enhancer = ImageEnhance.Contrast(img)
enhanced = enhancer.enhance(1.5)

# Convert to array
import numpy as np
img_array = np.array(img)

# Save
img.save('output.jpg')
```

**Key Features:**
- Image opening/saving
- Basic transformations
- Image filters
- Format conversion
- Image enhancement

---

## Data Visualization

### 16. Plotly

**What it is:**
Interactive visualization library. Creates interactive, publication-quality graphs.

**Why we use it:**
- **Interactive:** Interactive plots with hover, zoom, pan
- **Web-ready:** JavaScript-based, works in notebooks
- **Beautiful:** Publication-quality graphics
- **3D plots:** 3D visualizations

**Where to use:**
- Interactive dashboards
- Web applications
- When you need interactive plots
- 3D visualizations
- Time series plots with zoom

**Example Use Cases:**
```python
import plotly.express as px
import plotly.graph_objects as go

# Simple scatter plot
fig = px.scatter(df, x='feature1', y='feature2', color='target')
fig.show()

# 3D plot
fig = px.scatter_3d(df, x='x', y='y', z='z', color='target')
fig.show()

# Interactive line plot
fig = px.line(df, x='date', y='value', color='category')
fig.show()

# Heatmap
fig = px.imshow(df.corr(), color_continuous_scale='RdBu')
fig.show()
```

**Key Features:**
- Interactive plots
- Multiple plot types
- 3D visualizations
- Dash (web applications)
- Export to HTML

---

## Utilities & Tools

### 17. Jupyter Notebooks / JupyterLab

**What it is:**
Web-based interactive development environment for creating notebooks.

**Why we use it:**
- **Interactive:** Run code in cells
- **Documentation:** Mix code, text, visualizations
- **Experimentation:** Great for data exploration
- **Sharing:** Easy to share with others

**Where to use:**
- Data exploration
- Model development
- Prototyping
- Teaching and presentations
- Documentation

**Features:**
- Code cells (Python, R, Julia, etc.)
- Markdown cells (documentation)
- Inline visualizations
- Easy sharing (export to HTML, PDF)

---

### 18. tqdm

**What it is:**
Fast, extensible progress bar for loops and iterables.

**Why we use it:**
- **Progress tracking:** Show progress of loops
- **Time estimation:** Estimate remaining time
- **User-friendly:** Better user experience
- **Minimal code:** Just wrap iterator

**Where to use:**
- Long-running loops
- Data processing
- Model training iterations
- File operations

**Example Use Cases:**
```python
from tqdm import tqdm
import time

# Progress bar for loop
for i in tqdm(range(100)):
    time.sleep(0.1)

# Progress bar for iterable
data = [1, 2, 3, 4, 5]
for item in tqdm(data):
    process(item)

# Custom description
for i in tqdm(range(100), desc="Processing"):
    process(i)
```

---

### 19. pickle / joblib

**What it is:**
Python libraries for serializing (saving) and deserializing (loading) Python objects.

**Why we use it:**
- **Model saving:** Save trained models
- **Data caching:** Cache preprocessed data
- **Persistence:** Save Python objects to disk

**Where to use:**
- Saving trained models
- Caching preprocessed data
- Saving any Python object

**Example Use Cases:**
```python
import pickle
import joblib

# Save model (pickle)
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

# Load model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

# Save model (joblib - better for sklearn)
joblib.dump(model, 'model.joblib')
model = joblib.load('model.joblib')
```

**Key Differences:**
- **pickle:** General-purpose serialization
- **joblib:** Optimized for NumPy arrays (faster for sklearn models)

---

### 20. requests

**What it is:**
HTTP library for making requests to web APIs.

**Why we use it:**
- **API access:** Access web APIs
- **Data fetching:** Download datasets
- **Web scraping:** Part of web scraping pipeline
- **Simple:** Easy-to-use API

**Where to use:**
- Fetching data from APIs
- Downloading datasets
- Web scraping
- REST API integration

**Example Use Cases:**
```python
import requests

# GET request
response = requests.get('https://api.example.com/data')
data = response.json()

# POST request
response = requests.post(
    'https://api.example.com/predict',
    json={'features': [1, 2, 3]}
)

# Download file
response = requests.get('https://example.com/file.csv')
with open('file.csv', 'wb') as f:
    f.write(response.content)
```

---

## Installation Guide

### Basic Installation

```bash
# Core data science
pip install numpy pandas matplotlib seaborn

# Machine learning
pip install scikit-learn xgboost lightgbm

# Deep learning
pip install tensorflow torch torchvision

# NLP
pip install nltk spacy transformers

# Computer vision
pip install opencv-python pillow

# Visualization
pip install plotly

# Utilities
pip install jupyter tqdm requests
```

### Conda Installation (Alternative)

```bash
# Create environment
conda create -n ml_env python=3.9

# Activate environment
conda activate ml_env

# Install packages
conda install numpy pandas matplotlib scikit-learn
conda install -c conda-forge tensorflow
```

### Common Installation Issues

**1. TensorFlow GPU:**
```bash
# Install CUDA and cuDNN first
pip install tensorflow-gpu
```

**2. OpenCV:**
```bash
pip install opencv-python  # Basic
pip install opencv-contrib-python  # Full features
```

**3. spaCy models:**
```bash
python -m spacy download en_core_web_sm
```

**4. NLTK data:**
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
```

---

## Module Selection Guide

### For Beginners:
1. **Start with:** NumPy, Pandas, Matplotlib
2. **Then add:** Scikit-learn, Seaborn
3. **Progress to:** TensorFlow/Keras basics

### For Intermediate:
1. **Add:** XGBoost, LightGBM
2. **Learn:** TensorFlow/Keras advanced
3. **Explore:** NLP libraries (NLTK, spaCy)

### For Advanced:
1. **Master:** PyTorch or TensorFlow
2. **Specialize:** Transformers, OpenCV
3. **Deploy:** TensorFlow Serving, ONNX

### By Project Type:

**Tabular Data:**
- Pandas, NumPy, Scikit-learn, XGBoost, LightGBM

**Images:**
- OpenCV, PIL, TensorFlow/Keras, PyTorch

**Text/NLP:**
- NLTK, spaCy, Transformers

**Time Series:**
- Pandas, Statsmodels, Prophet, LSTM (TensorFlow/PyTorch)

**Reinforcement Learning:**
- OpenAI Gym, Stable Baselines, TensorFlow/PyTorch

---

## Best Practices

1. **Virtual Environments:** Always use virtual environments
2. **Version Control:** Pin package versions (requirements.txt)
3. **Documentation:** Read official docs
4. **Start Simple:** Use high-level APIs first
5. **Optimize Later:** Don't prematurely optimize

**Example requirements.txt:**
```
numpy==1.21.0
pandas==1.3.0
scikit-learn==1.0.0
tensorflow==2.8.0
matplotlib==3.4.0
```

---

## Summary Table

| Library | Category | Use Case | Difficulty |
|---------|----------|----------|------------|
| NumPy | Core | Mathematical operations | Easy |
| Pandas | Core | Data manipulation | Easy |
| Matplotlib | Visualization | Static plots | Easy |
| Seaborn | Visualization | Statistical plots | Easy |
| Scikit-learn | ML | Machine learning | Medium |
| XGBoost | ML | Gradient boosting | Medium |
| LightGBM | ML | Fast gradient boosting | Medium |
| TensorFlow | DL | Deep learning | Hard |
| Keras | DL | Neural networks | Medium |
| PyTorch | DL | Research/experiments | Hard |
| NLTK | NLP | Text processing | Easy |
| spaCy | NLP | Production NLP | Medium |
| Transformers | NLP | Pre-trained models | Hard |
| OpenCV | CV | Image/video processing | Medium |
| PIL | CV | Simple image ops | Easy |
| Plotly | Visualization | Interactive plots | Medium |

---

**Total Modules Covered:** 20+  
**Categories:** 7  
**Use Cases:** 100+  
**Prepared by:** Nitish  
**Date:** 2024

---

**Master these modules and you'll be well-equipped for any AI/ML project! 🚀**

