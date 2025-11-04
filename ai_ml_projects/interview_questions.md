# 🎯 AI/ML Interview Questions & Answers by Nitish

Comprehensive collection of interview questions with detailed answers for Easy, Medium, and Hard difficulty levels.

---

## 📚 Table of Contents

- [Easy Questions](#easy-questions)
- [Medium Questions](#medium-questions)
- [Hard Questions](#hard-questions)
- [Bonus: Coding Problems](#bonus-coding-problems)

---

## Easy Questions

### 1. What is Machine Learning?

**Answer:**
Machine Learning is a subset of Artificial Intelligence that enables computers to learn and make decisions from data without being explicitly programmed for every task. Instead of writing rules, ML algorithms identify patterns in data and make predictions or classifications.

**Explanation:**
- **Traditional Programming:** Input → Program (rules) → Output
- **Machine Learning:** Input + Output → Algorithm learns → Makes predictions

**Example:** Instead of coding rules like "if email contains 'free money' then spam", ML learns from thousands of labeled emails (spam/ham) and automatically identifies spam patterns.

---

### 2. What is the difference between Supervised and Unsupervised Learning?

**Answer:**

**Supervised Learning:**
- Uses labeled data (input-output pairs)
- Model learns to map inputs to known outputs
- Examples: Classification, Regression
- Use cases: Email spam detection, house price prediction

**Unsupervised Learning:**
- Uses unlabeled data (only inputs)
- Model finds hidden patterns or structures
- Examples: Clustering, Dimensionality Reduction
- Use cases: Customer segmentation, anomaly detection

**Explanation:**
- **Supervised:** Teacher shows answers → Student learns → Student answers similar questions
- **Unsupervised:** Student explores data → Finds patterns → Groups similar items

---

### 3. What is Overfitting in Machine Learning?

**Answer:**
Overfitting occurs when a model learns the training data too well, including noise and random fluctuations, resulting in poor performance on new, unseen data.

**Signs of Overfitting:**
- High accuracy on training data
- Low accuracy on test data
- Large gap between train and test performance

**Solutions:**
1. Use more training data
2. Reduce model complexity
3. Regularization (L1, L2)
4. Cross-validation
5. Early stopping
6. Dropout (for neural networks)

**Example:**
```
Training Accuracy: 98%
Test Accuracy: 65%
Gap: 33% → Overfitting!
```

---

### 4. What is Cross-Validation?

**Answer:**
Cross-validation is a technique to assess how well a model generalizes to unseen data by splitting the dataset into multiple folds and training/testing on different combinations.

**K-Fold Cross-Validation:**
1. Split data into K folds (e.g., K=5)
2. Train on K-1 folds, test on remaining fold
3. Repeat K times
4. Average the results

**Benefits:**
- More reliable performance estimate
- Better use of limited data
- Reduces variance in model evaluation

**Example:**
```
5-Fold CV:
Fold 1: Train on [2,3,4,5], Test on [1] → Accuracy: 85%
Fold 2: Train on [1,3,4,5], Test on [2] → Accuracy: 87%
Fold 3: Train on [1,2,4,5], Test on [3] → Accuracy: 86%
Fold 4: Train on [1,2,3,5], Test on [4] → Accuracy: 88%
Fold 5: Train on [1,2,3,4], Test on [5] → Accuracy: 85%
Average Accuracy: 86.2%
```

---

### 5. What are the main evaluation metrics for Classification?

**Answer:**

**Accuracy:** Overall correctness
```
Accuracy = (TP + TN) / (TP + TN + FP + FN)
```

**Precision:** How many predicted positives are actually positive
```
Precision = TP / (TP + FP)
```

**Recall (Sensitivity):** How many actual positives were found
```
Recall = TP / (TP + FN)
```

**F1-Score:** Harmonic mean of Precision and Recall
```
F1 = 2 × (Precision × Recall) / (Precision + Recall)
```

**Confusion Matrix:**
```
                Predicted
            Positive  Negative
Actual Positive  TP     FN
       Negative  FP     TN
```

**Example:**
- **Accuracy:** Out of 100 emails, 90 correctly classified → 90%
- **Precision:** 10 predicted spam, 8 actual spam → 80%
- **Recall:** 12 actual spam, 8 found → 66.7%

---

## Medium Questions

### 6. Explain the Bias-Variance Tradeoff

**Answer:**
The bias-variance tradeoff is a fundamental concept in ML that describes the relationship between model complexity and prediction error.

**Bias:** Error from overly simplistic assumptions
- High Bias = Underfitting (too simple)
- Low model complexity
- Model misses important patterns

**Variance:** Error from sensitivity to small fluctuations
- High Variance = Overfitting (too complex)
- High model complexity
- Model learns noise

**Total Error = Bias² + Variance + Irreducible Error**

**Visualization:**
```
Low Bias, Low Variance → Perfect Model (ideal)
Low Bias, High Variance → Overfitting
High Bias, Low Variance → Underfitting
High Bias, High Variance → Worst Model
```

**Solution:**
- Find optimal complexity that balances bias and variance
- Use regularization to control complexity
- Ensemble methods (reduce variance)

**Example:**
- **Linear Regression:** Low variance, high bias (simple model)
- **Polynomial Regression (degree 10):** High variance, low bias (complex model)
- **Polynomial Regression (degree 3):** Balanced (optimal)

---

### 7. What is Gradient Descent and how does it work?

**Answer:**
Gradient Descent is an optimization algorithm used to minimize the cost function by iteratively moving in the direction of steepest descent (negative gradient).

**Algorithm:**
1. Start with random parameters (θ)
2. Calculate gradient of cost function
3. Update parameters: θ = θ - α × ∇J(θ)
4. Repeat until convergence

**Key Components:**
- **Learning Rate (α):** Step size
- **Gradient:** Direction of steepest increase
- **Cost Function:** What we're minimizing (e.g., MSE, Cross-Entropy)

**Types:**
1. **Batch GD:** Uses all training data
2. **Stochastic GD:** Uses one sample at a time
3. **Mini-batch GD:** Uses small batches (most common)

**Example (Linear Regression):**
```python
# Cost: J(θ) = (1/2m) × Σ(h(x) - y)²
# Gradient: ∇J = (1/m) × Σ(h(x) - y) × x
# Update: θ = θ - α × ∇J

for epoch in range(iterations):
    predictions = X @ theta
    error = predictions - y
    gradient = (1/m) * X.T @ error
    theta = theta - learning_rate * gradient
```

**Visualization:**
- Imagine standing on a mountain (cost function)
- Gradient points to steepest upward direction
- Negative gradient points downhill
- Take steps downhill → reach valley (minimum)

---

### 8. Explain Decision Trees and Random Forest

**Answer:**

**Decision Tree:**
- Tree-like model for decisions
- Nodes = features, Branches = conditions, Leaves = outcomes
- Uses information gain or Gini impurity to split

**How it works:**
1. Start with root node (all data)
2. Find best feature to split on
3. Split data based on condition
4. Repeat for each branch
5. Stop when pure enough or max depth reached

**Random Forest:**
- Ensemble of many decision trees
- Each tree trained on random subset of data (bootstrap)
- Each split uses random subset of features
- Final prediction = majority vote (classification) or average (regression)

**Key Differences:**
| Feature | Decision Tree | Random Forest |
|---------|--------------|---------------|
| Trees | 1 | Many (100+) |
| Overfitting | High risk | Lower risk |
| Performance | Variable | More stable |
| Interpretability | High | Lower |

**Why Random Forest works:**
- **Bootstrap Aggregating (Bagging):** Reduces variance
- **Feature Randomness:** Prevents overfitting
- **Multiple Models:** Averages out errors

**Example:**
```
Predicting if person buys product:
Tree 1: Age > 30? → Yes → Income > 50k? → Yes → BUY
Tree 2: Gender = M? → Yes → Age > 25? → Yes → BUY
Tree 3: Income > 40k? → Yes → Age > 35? → No → DON'T BUY

Random Forest: 2 votes BUY, 1 vote DON'T → Final: BUY
```

---

### 9. What is Regularization and explain L1 vs L2?

**Answer:**
Regularization prevents overfitting by adding a penalty term to the cost function, discouraging complex models.

**L1 Regularization (Lasso):**
- Adds sum of absolute values of weights
- Cost = Original Cost + λ × Σ|w|
- **Effect:** Can shrink weights to exactly zero (feature selection)
- **Use:** When you want feature selection

**L2 Regularization (Ridge):**
- Adds sum of squared weights
- Cost = Original Cost + λ × Σw²
- **Effect:** Shrinks weights but rarely to zero
- **Use:** When you want to keep all features

**Elastic Net:**
- Combines L1 and L2
- Cost = Original Cost + λ₁ × Σ|w| + λ₂ × Σw²

**Mathematical Formulation:**

**Lasso (L1):**
```
J(θ) = MSE + λ × Σ|θᵢ|
```

**Ridge (L2):**
```
J(θ) = MSE + λ × Σθᵢ²
```

**Example:**
```
Weights: [0.5, 0.3, -0.2, 0.1, 0.05]

L1 Penalty: 0.5 + 0.3 + 0.2 + 0.1 + 0.05 = 1.15
L2 Penalty: 0.25 + 0.09 + 0.04 + 0.01 + 0.0025 = 0.3925

With λ = 0.1:
L1 adds: 0.115 to cost
L2 adds: 0.03925 to cost

L1 will push small weights to 0 (feature selection)
L2 will shrink all weights proportionally
```

---

### 10. Explain Principal Component Analysis (PCA)

**Answer:**
PCA is a dimensionality reduction technique that transforms data into lower dimensions while preserving maximum variance.

**How it works:**
1. Standardize the data
2. Calculate covariance matrix
3. Find eigenvectors and eigenvalues
4. Sort by eigenvalues (descending)
5. Select top K principal components
6. Transform data to new space

**Key Concepts:**
- **Principal Components:** New orthogonal axes
- **Eigenvalues:** Variance explained by each component
- **Explained Variance Ratio:** % of variance captured

**Steps:**
```python
# 1. Standardize
X_scaled = (X - mean) / std

# 2. Covariance Matrix
C = (1/n) × X_scaled.T × X_scaled

# 3. Eigen Decomposition
eigenvalues, eigenvectors = eig(C)

# 4. Sort and select top K
top_k_indices = argsort(eigenvalues)[-k:]
principal_components = eigenvectors[:, top_k_indices]

# 5. Transform
X_reduced = X_scaled @ principal_components
```

**Benefits:**
- Reduces dimensionality
- Removes noise
- Speeds up training
- Visualizes high-dimensional data

**Example:**
```
Original Data: 100 features
After PCA: 10 principal components (captures 95% variance)
→ 10x reduction in dimensions
```

---

## Hard Questions

### 11. Explain Backpropagation in Neural Networks

**Answer:**
Backpropagation is an algorithm for training neural networks by computing gradients of the loss function with respect to weights using the chain rule of calculus.

**Forward Pass:**
1. Input → Hidden Layer → Output Layer
2. Calculate activation at each layer
3. Compute loss

**Backward Pass:**
1. Compute gradient of loss w.r.t. output
2. Propagate gradients backward layer by layer
3. Use chain rule to compute gradients
4. Update weights using gradients

**Mathematical Formulation:**

For a neural network with:
- Input: x
- Hidden layer: h = σ(W₁x + b₁)
- Output: y = σ(W₂h + b₂)
- Loss: L = (y - target)²

**Backpropagation Steps:**

1. **Output Layer Gradient:**
```
∂L/∂y = 2(y - target)
∂L/∂W₂ = (∂L/∂y) × (∂y/∂W₂) = (∂L/∂y) × σ'(W₂h + b₂) × h
```

2. **Hidden Layer Gradient:**
```
∂L/∂h = (∂L/∂y) × (∂y/∂h) = (∂L/∂y) × σ'(W₂h + b₂) × W₂
∂L/∂W₁ = (∂L/∂h) × (∂h/∂W₁) = (∂L/∂h) × σ'(W₁x + b₁) × x
```

**Chain Rule Application:**
```
∂L/∂W₁ = (∂L/∂y) × (∂y/∂h) × (∂h/∂W₁)
```

**Pseudocode:**
```python
# Forward pass
h = sigmoid(W1 @ x + b1)
y = sigmoid(W2 @ h + b2)
loss = (y - target)**2

# Backward pass
dL_dy = 2 * (y - target)
dL_dh = dL_dy * sigmoid_derivative(W2 @ h + b2) * W2
dL_dW2 = dL_dy * sigmoid_derivative(W2 @ h + b2) * h
dL_dW1 = dL_dh * sigmoid_derivative(W1 @ x + b1) * x

# Update weights
W2 = W2 - learning_rate * dL_dW2
W1 = W1 - learning_rate * dL_dW1
```

**Why it's efficient:**
- Computes all gradients in one pass
- Reuses computed values (avoid redundant calculations)
- Scales well with network size

---

### 12. Explain Long Short-Term Memory (LSTM) Networks

**Answer:**
LSTM is a type of Recurrent Neural Network (RNN) designed to remember long-term dependencies by solving the vanishing gradient problem in traditional RNNs.

**Problems with Standard RNN:**
- Vanishing gradients over long sequences
- Can't remember long-term dependencies
- Information loss through time

**LSTM Solution:**
Uses a "cell state" that acts as a conveyor belt, allowing information to flow unchanged, with gates that control what to remember/forget.

**LSTM Architecture:**

**Components:**
1. **Cell State (Cₜ):** Long-term memory (maintained through time)
2. **Hidden State (hₜ):** Short-term memory (output at each step)
3. **Forget Gate:** What to forget from cell state
4. **Input Gate:** What new information to store
5. **Output Gate:** What parts of cell state to output

**Gates (all use sigmoid → values between 0 and 1):**

**Forget Gate:**
```
fₜ = σ(Wf · [hₜ₋₁, xₜ] + bf)
```

**Input Gate:**
```
iₜ = σ(Wi · [hₜ₋₁, xₜ] + bi)
C̃ₜ = tanh(WC · [hₜ₋₁, xₜ] + bC)
```

**Update Cell State:**
```
Cₜ = fₜ × Cₜ₋₁ + iₜ × C̃ₜ
```

**Output Gate:**
```
oₜ = σ(Wo · [hₜ₋₁, xₜ] + bo)
hₜ = oₜ × tanh(Cₜ)
```

**Why LSTM Works:**
- **Forget Gate:** Selectively forgets irrelevant information
- **Input Gate:** Adds important new information
- **Cell State:** Carries information through time without degradation
- **Gradient Flow:** Cell state allows gradients to flow better

**Example:**
```
Sentence: "The cat, which was very old, sat on the mat"

Traditional RNN: May forget "cat" by the time it reaches "sat"
LSTM: Remembers "cat" through the long sequence using cell state
```

**Applications:**
- Language translation
- Speech recognition
- Time series prediction
- Text generation

---

### 13. Explain Attention Mechanism in Transformers

**Answer:**
Attention mechanism allows a model to focus on relevant parts of the input when making predictions, originally developed for sequence-to-sequence models and later became the core of Transformers.

**Key Concept:**
Instead of using all information equally, attention assigns weights to different parts of input based on relevance.

**Self-Attention Formula:**
```
Attention(Q, K, V) = softmax(QKᵀ / √dₖ) × V
```

Where:
- **Q (Query):** What we're looking for
- **K (Key):** What each position has
- **V (Value):** Actual content at each position
- **dₖ:** Dimension for scaling

**Steps:**
1. Create Q, K, V matrices from input
2. Compute attention scores: QKᵀ
3. Scale by √dₖ (prevents extreme values)
4. Apply softmax (get attention weights)
5. Multiply by V (weighted combination)

**Multi-Head Attention:**
- Multiple attention heads (different Q, K, V)
- Each head learns different relationships
- Concatenate all heads → Linear transformation

**Transformer Architecture:**
```
Encoder:
  - Input Embedding
  - Positional Encoding
  - Multi-Head Self-Attention
  - Feed Forward Network
  - Residual Connections + Layer Norm

Decoder:
  - Masked Multi-Head Self-Attention
  - Encoder-Decoder Attention
  - Feed Forward Network
```

**Why Attention Works:**
1. **Parallelization:** Unlike RNNs, all positions processed simultaneously
2. **Long-range Dependencies:** Directly connects distant positions
3. **Interpretability:** Attention weights show what model focuses on
4. **Flexibility:** Can handle variable-length sequences

**Example:**
```
Input: "I love machine learning"
Attention weights when predicting "learning":
- "I": 0.1
- "love": 0.1
- "machine": 0.7  ← High attention (most relevant)
- "learning": 0.1
```

**Applications:**
- BERT, GPT (Language models)
- Vision Transformers (ViT)
- Machine translation
- Question answering

---

### 14. Explain Batch Normalization and why it works

**Answer:**
Batch Normalization is a technique that normalizes layer inputs by adjusting and scaling activations, making training more stable and faster.

**How it works:**
1. Compute mean and variance for each mini-batch
2. Normalize activations
3. Scale and shift with learnable parameters

**Formula:**
```
BN(x) = γ × ((x - μ) / √(σ² + ε)) + β
```

Where:
- **μ:** Batch mean
- **σ²:** Batch variance
- **γ (gamma):** Scale parameter (learnable)
- **β (beta):** Shift parameter (learnable)
- **ε:** Small constant (prevents division by zero)

**During Training:**
- Use statistics from current mini-batch

**During Inference:**
- Use running average of statistics from training

**Benefits:**
1. **Faster Training:** Allows higher learning rates
2. **Reduced Internal Covariate Shift:** Stabilizes distribution of inputs
3. **Regularization Effect:** Reduces overfitting (slight)
4. **Less Sensitive to Initialization:** More forgiving weight initialization

**Why it works:**
- **Internal Covariate Shift:** Distribution of inputs to each layer changes as weights update → slows training
- **BN Solution:** Normalizes inputs → consistent distribution → faster convergence

**Placement:**
- **Before activation:** Most common (BN → Activation)
- **After activation:** Sometimes used

**Example:**
```
Layer Input: [10, 20, 30, 40, 50]
Mean: 30, Variance: 200

Normalized: [-0.71, -0.35, 0, 0.35, 0.71]
After BN: γ × normalized + β

With γ=2, β=1: [-0.42, 0.3, 1, 1.7, 2.42]
```

**Side Effects:**
- **Batch Size Dependency:** Smaller batches → less stable statistics
- **Training vs Inference:** Different behavior (solved with running stats)

---

### 15. Explain Generative Adversarial Networks (GANs)

**Answer:**
GANs are a framework for training generative models by pitting two neural networks against each other: a Generator and a Discriminator.

**Architecture:**
- **Generator (G):** Creates fake data from random noise
- **Discriminator (D):** Distinguishes real from fake data

**Training Process (Adversarial):**
1. **Generator** tries to fool discriminator
2. **Discriminator** tries to correctly classify real vs fake
3. Both networks improve through competition

**Objective Function:**
```
min_G max_D V(D, G) = E[log D(x)] + E[log(1 - D(G(z)))]
```

Where:
- **D(x):** Probability that x is real
- **G(z):** Generator output from noise z
- **D(G(z)):** Discriminator's probability that generated data is real

**Training Steps:**

**Step 1: Train Discriminator**
- Maximize: log(D(real)) + log(1 - D(G(z)))
- Learn to distinguish real from fake

**Step 2: Train Generator**
- Minimize: log(1 - D(G(z)))
- Learn to generate data that fools discriminator

**Alternate Training:**
- Train D for k steps
- Train G for 1 step
- Repeat until convergence

**Challenges:**
1. **Mode Collapse:** Generator produces limited variety
2. **Training Instability:** Hard to balance G and D
3. **Non-convergence:** Networks may not reach equilibrium
4. **Evaluation:** Difficult to measure quality

**Variants:**
- **DCGAN:** Deep Convolutional GAN
- **WGAN:** Wasserstein GAN (more stable)
- **StyleGAN:** High-quality image generation
- **CycleGAN:** Unpaired image-to-image translation

**Example:**
```
Generator learns to create fake images:
Noise → Generator → Fake Image

Discriminator learns to classify:
Real Image → Discriminator → "Real" (1.0)
Fake Image → Discriminator → "Fake" (0.0)

After training:
Fake Image → Discriminator → "Real" (0.9) ✓ Generator wins!
```

**Applications:**
- Image generation
- Data augmentation
- Image super-resolution
- Art creation
- Deepfakes (ethical concerns)

---

## Bonus: Coding Problems

### 16. Implement Gradient Descent for Linear Regression

**Problem:**
Implement gradient descent to find optimal parameters for linear regression.

**Solution:**
```python
import numpy as np

def gradient_descent(X, y, learning_rate=0.01, iterations=1000):
    """
    X: features (m samples, n features)
    y: target (m samples)
    """
    m, n = X.shape
    theta = np.zeros(n)  # Initialize parameters
    
    for i in range(iterations):
        # Forward pass: predictions
        predictions = X @ theta
        
        # Compute error
        error = predictions - y
        
        # Compute gradient
        gradient = (1/m) * X.T @ error
        
        # Update parameters
        theta = theta - learning_rate * gradient
        
        # Optional: Compute cost
        cost = (1/(2*m)) * np.sum(error**2)
        if i % 100 == 0:
            print(f"Iteration {i}: Cost = {cost:.4f}")
    
    return theta

# Example usage
X = np.array([[1, 1], [1, 2], [1, 3], [1, 4]])
y = np.array([2, 3, 4, 5])
theta = gradient_descent(X, y, learning_rate=0.01, iterations=1000)
print(f"Final parameters: {theta}")
```

**Explanation:**
- **Hypothesis:** h(x) = θ₀ + θ₁x
- **Cost Function:** J(θ) = (1/2m) × Σ(h(x) - y)²
- **Gradient:** ∇J = (1/m) × Σ(h(x) - y) × x
- **Update Rule:** θ = θ - α × ∇J

---

### 17. Implement K-Means Clustering

**Problem:**
Implement K-Means clustering algorithm from scratch.

**Solution:**
```python
import numpy as np
import matplotlib.pyplot as plt

def kmeans(X, k, max_iters=100):
    """
    X: data points (m samples, n features)
    k: number of clusters
    """
    m, n = X.shape
    
    # Initialize centroids randomly
    centroids = X[np.random.choice(m, k, replace=False)]
    
    for _ in range(max_iters):
        # Assign points to nearest centroid
        distances = np.sqrt(((X - centroids[:, np.newaxis])**2).sum(axis=2))
        labels = np.argmin(distances, axis=0)
        
        # Update centroids
        new_centroids = np.array([X[labels == i].mean(axis=0) 
                                 for i in range(k)])
        
        # Check convergence
        if np.allclose(centroids, new_centroids):
            break
        
        centroids = new_centroids
    
    return centroids, labels

# Example usage
np.random.seed(42)
X = np.random.randn(100, 2)
centroids, labels = kmeans(X, k=3)
print(f"Centroids: {centroids}")
print(f"Labels: {labels}")
```

**Explanation:**
1. **Initialize:** Randomly choose k centroids
2. **Assign:** Each point to nearest centroid
3. **Update:** Move centroids to mean of assigned points
4. **Repeat:** Until convergence or max iterations

---

### 18. Implement a Simple Neural Network

**Problem:**
Implement a simple 2-layer neural network with backpropagation.

**Solution:**
```python
import numpy as np

class SimpleNN:
    def __init__(self, input_size, hidden_size, output_size, learning_rate=0.01):
        self.lr = learning_rate
        
        # Initialize weights
        self.W1 = np.random.randn(input_size, hidden_size) * 0.01
        self.b1 = np.zeros((1, hidden_size))
        self.W2 = np.random.randn(hidden_size, output_size) * 0.01
        self.b2 = np.zeros((1, output_size))
    
    def sigmoid(self, x):
        return 1 / (1 + np.exp(-np.clip(x, -250, 250)))
    
    def sigmoid_derivative(self, x):
        s = self.sigmoid(x)
        return s * (1 - s)
    
    def forward(self, X):
        self.z1 = X @ self.W1 + self.b1
        self.a1 = self.sigmoid(self.z1)
        self.z2 = self.a1 @ self.W2 + self.b2
        self.a2 = self.sigmoid(self.z2)
        return self.a2
    
    def backward(self, X, y, output):
        m = X.shape[0]
        
        # Output layer
        dz2 = output - y
        dW2 = (1/m) * self.a1.T @ dz2
        db2 = (1/m) * np.sum(dz2, axis=0, keepdims=True)
        
        # Hidden layer
        da1 = dz2 @ self.W2.T
        dz1 = da1 * self.sigmoid_derivative(self.z1)
        dW1 = (1/m) * X.T @ dz1
        db1 = (1/m) * np.sum(dz1, axis=0, keepdims=True)
        
        # Update weights
        self.W2 -= self.lr * dW2
        self.b2 -= self.lr * db2
        self.W1 -= self.lr * dW1
        self.b1 -= self.lr * db1
    
    def train(self, X, y, epochs=1000):
        for epoch in range(epochs):
            output = self.forward(X)
            self.backward(X, y, output)
            
            if epoch % 100 == 0:
                loss = np.mean((output - y)**2)
                print(f"Epoch {epoch}: Loss = {loss:.4f}")

# Example usage
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])  # XOR problem

nn = SimpleNN(input_size=2, hidden_size=4, output_size=1)
nn.train(X, y, epochs=1000)
predictions = nn.forward(X)
print(f"Predictions: {predictions}")
```

**Explanation:**
- **Forward Pass:** Input → Hidden → Output
- **Backward Pass:** Compute gradients using chain rule
- **Weight Update:** Gradient descent

---

## 📝 Tips for Interview Success

1. **Understand Concepts Deeply:** Don't just memorize, understand why
2. **Practice Coding:** Implement algorithms from scratch
3. **Explain Clearly:** Use examples and analogies
4. **Think Aloud:** Show your problem-solving process
5. **Ask Questions:** Clarify requirements before coding

---

## 🔗 Additional Resources

- **Scikit-learn Documentation:** Algorithm implementations
- **TensorFlow/Keras:** Deep learning examples
- **Kaggle:** Practice problems and datasets
- **LeetCode:** Coding interview preparation
- **Research Papers:** Stay updated with latest developments

---

**Good luck with your interviews! 🚀**

**Prepared by:** Nitish  
**Date:** 2024  
**Total Questions:** 18 (5 Easy + 5 Medium + 5 Hard + 3 Coding)

