"""
DAY 27-28: Practice & Review - Combine All Concepts
=====================================================

This day combines all math concepts learned:
- Linear Algebra
- Calculus
- Probability
- Statistics

Practice problems integrating multiple concepts.
"""

import math
import random
from collections import Counter

# ============================================================================
# COMPREHENSIVE PROBLEM 1: Matrix Statistics
# ============================================================================

def matrix_statistics(matrix):
    """
    Calculate statistics for each row and column of matrix.
    Combines linear algebra and statistics.
    """
    def calculate_mean(arr):
        return sum(arr) / len(arr) if arr else 0
    
    def calculate_variance(arr):
        if not arr or len(arr) < 2:
            return 0
        mean = calculate_mean(arr)
        return sum((x - mean) ** 2 for x in arr) / (len(arr) - 1)
    
    rows_stats = []
    for row in matrix:
        rows_stats.append({
            'mean': calculate_mean(row),
            'variance': calculate_variance(row)
        })
    
    cols_stats = []
    for j in range(len(matrix[0])):
        col = [matrix[i][j] for i in range(len(matrix))]
        cols_stats.append({
            'mean': calculate_mean(col),
            'variance': calculate_variance(col)
        })
    
    return rows_stats, cols_stats

print("=" * 60)
print("MATRIX STATISTICS")
print("=" * 60)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
row_stats, col_stats = matrix_statistics(matrix)
print("Matrix:")
for row in matrix:
    print(row)
print("\nRow statistics:")
for i, stats in enumerate(row_stats):
    print(f"Row {i}: mean={stats['mean']:.2f}, variance={stats['variance']:.2f}")
print("\nColumn statistics:")
for j, stats in enumerate(col_stats):
    print(f"Col {j}: mean={stats['mean']:.2f}, variance={stats['variance']:.2f}")
print("-" * 60)


# ============================================================================
# COMPREHENSIVE PROBLEM 2: Monte Carlo Matrix Operations
# ============================================================================

def monte_carlo_matrix_multiply(A, B, num_samples=1000):
    """
    Approximate matrix multiplication using Monte Carlo sampling.
    Combines probability and linear algebra.
    """
    n, m = len(A), len(A[0])
    p = len(B[0])
    
    # Randomly sample entries
    result = [[0 for _ in range(p)] for _ in range(n)]
    
    for _ in range(num_samples):
        i = random.randint(0, n - 1)
        k = random.randint(0, m - 1)
        j = random.randint(0, p - 1)
        
        result[i][j] += A[i][k] * B[k][j]
    
    # Scale by number of samples
    scale = (n * m * p) / num_samples
    result = [[result[i][j] * scale for j in range(p)] for i in range(n)]
    
    return result

print("\nMONTE CARLO MATRIX MULTIPLICATION")
print("=" * 60)
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

# Regular multiplication
regular_result = [[sum(A[i][k] * B[k][j] for k in range(len(A[0]))) 
                   for j in range(len(B[0]))] 
                  for i in range(len(A))]

# Monte Carlo approximation
monte_carlo_result = monte_carlo_matrix_multiply(A, B, num_samples=10000)

print("Matrix A:")
for row in A:
    print(row)
print("\nMatrix B:")
for row in B:
    print(row)
print("\nRegular multiplication:")
for row in regular_result:
    print([f"{x:.2f}" for x in row])
print("\nMonte Carlo approximation:")
for row in monte_carlo_result:
    print([f"{x:.2f}" for x in row])
print("-" * 60)


# ============================================================================
# COMPREHENSIVE PROBLEM 3: Gradient Descent with Statistics
# ============================================================================

def gradient_descent_with_statistics(data_points, learning_rate=0.01, iterations=1000):
    """
    Use gradient descent to fit line and calculate statistics.
    Combines calculus, statistics, and optimization.
    """
    def loss_function(m, b, points):
        """Mean squared error"""
        return sum((m * x + b - y) ** 2 for x, y in points) / len(points)
    
    def gradient_m(m, b, points):
        """Derivative with respect to m"""
        return sum(2 * (m * x + b - y) * x for x, y in points) / len(points)
    
    def gradient_b(m, b, points):
        """Derivative with respect to b"""
        return sum(2 * (m * x + b - y) for x, y in points) / len(points)
    
    # Initialize
    m, b = 0, 0
    
    for _ in range(iterations):
        dm = gradient_m(m, b, data_points)
        db = gradient_b(m, b, data_points)
        m = m - learning_rate * dm
        b = b - learning_rate * db
    
    # Calculate statistics
    predictions = [m * x + b for x, y in data_points]
    residuals = [y - pred for pred, (x, y) in zip(predictions, data_points)]
    
    mean_residual = sum(residuals) / len(residuals)
    variance_residual = sum((r - mean_residual) ** 2 for r in residuals) / (len(residuals) - 1)
    
    return {
        'slope': m,
        'intercept': b,
        'mean_residual': mean_residual,
        'variance_residual': variance_residual,
        'rmse': math.sqrt(variance_residual)
    }

print("\nGRADIENT DESCENT WITH STATISTICS")
print("=" * 60)
# Generate sample data: y = 2x + 1 with noise
data = [(x, 2*x + 1 + random.uniform(-0.5, 0.5)) for x in range(1, 11)]
results = gradient_descent_with_statistics(data)
print(f"Data points: {data[:5]}...")
print(f"Fitted line: y = {results['slope']:.2f}x + {results['intercept']:.2f}")
print(f"Mean residual: {results['mean_residual']:.4f}")
print(f"Residual variance: {results['variance_residual']:.4f}")
print(f"RMSE: {results['rmse']:.4f}")
print("-" * 60)


# ============================================================================
# COMPREHENSIVE PROBLEM 4: Statistical Analysis of Matrix
# ============================================================================

def analyze_matrix_statistically(matrix):
    """
    Comprehensive statistical analysis of matrix.
    """
    # Flatten matrix
    all_values = [val for row in matrix for val in row]
    
    # Basic statistics
    mean = sum(all_values) / len(all_values)
    sorted_vals = sorted(all_values)
    n = len(sorted_vals)
    median = (sorted_vals[n//2] + sorted_vals[n//2 - 1]) / 2 if n % 2 == 0 else sorted_vals[n//2]
    
    # Variance and std dev
    variance = sum((x - mean) ** 2 for x in all_values) / (len(all_values) - 1)
    std_dev = math.sqrt(variance)
    
    # Mode
    counter = Counter(all_values)
    mode = counter.most_common(1)[0][0]
    
    # Correlation between rows
    row_correlations = []
    for i in range(len(matrix)):
        for j in range(i + 1, len(matrix)):
            # Simple correlation (dot product normalized)
            dot_product = sum(a * b for a, b in zip(matrix[i], matrix[j]))
            norm_i = math.sqrt(sum(a ** 2 for a in matrix[i]))
            norm_j = math.sqrt(sum(b ** 2 for b in matrix[j]))
            if norm_i > 0 and norm_j > 0:
                correlation = dot_product / (norm_i * norm_j)
                row_correlations.append((i, j, correlation))
    
    return {
        'mean': mean,
        'median': median,
        'mode': mode,
        'variance': variance,
        'std_dev': std_dev,
        'min': min(all_values),
        'max': max(all_values),
        'row_correlations': row_correlations
    }

print("\nSTATISTICAL ANALYSIS OF MATRIX")
print("=" * 60)
test_matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
stats = analyze_matrix_statistically(test_matrix)
print("Matrix:")
for row in test_matrix:
    print(row)
print(f"\nStatistics:")
print(f"Mean: {stats['mean']:.2f}")
print(f"Median: {stats['median']:.2f}")
print(f"Mode: {stats['mode']}")
print(f"Variance: {stats['variance']:.2f}")
print(f"Std Dev: {stats['std_dev']:.2f}")
print(f"Range: [{stats['min']}, {stats['max']}]")
print("-" * 60)


# ============================================================================
# COMPREHENSIVE PROBLEM 5: Probability in Matrix Operations
# ============================================================================

def probabilistic_matrix_search(matrix, target, probability_threshold=0.8):
    """
    Search matrix with probabilistic early termination.
    Combines probability and matrix operations.
    """
    rows, cols = len(matrix), len(matrix[0])
    found_positions = []
    search_probability = 1.0
    
    for i in range(rows):
        for j in range(cols):
            if matrix[i][j] == target:
                found_positions.append((i, j))
            
            # Decrease search probability
            search_probability *= 0.99
            if random.random() > search_probability:
                break
        
        if search_probability < probability_threshold:
            break
    
    return found_positions, search_probability

print("\nPROBABILISTIC MATRIX SEARCH")
print("=" * 60)
search_matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
target = 5
positions, prob = probabilistic_matrix_search(search_matrix, target)
print(f"Matrix: {search_matrix}")
print(f"Searching for {target}")
print(f"Found at positions: {positions}")
print(f"Search probability: {prob:.4f}")
print("-" * 60)


# ============================================================================
# REVIEW: Key Concepts Summary
# ============================================================================

print("\n" + "=" * 60)
print("KEY CONCEPTS REVIEW")
print("=" * 60)
print("""
LINEAR ALGEBRA:
- Vectors: Addition, subtraction, dot product, magnitude
- Matrices: Addition, multiplication, transpose
- Matrix problems: Rotation, spiral traversal, search

CALCULUS:
- Derivatives: Rate of change
- Gradient descent: Optimization algorithm
- Integration: Area under curve (trapezoidal, Simpson's rule)
- Newton's method: Root finding

PROBABILITY:
- Basic probability: P(A) = favorable/total
- Conditional probability: P(A|B) = P(A and B) / P(B)
- Bayes theorem: P(A|B) = P(B|A) * P(A) / P(B)
- Randomized algorithms: Quick select, reservoir sampling

STATISTICS:
- Central tendency: Mean, median, mode
- Dispersion: Variance, standard deviation
- Percentiles and quartiles
- Correlation and covariance
- Outlier detection: IQR, Z-score methods

INTEGRATION:
- Combine multiple concepts in complex problems
- Matrix statistics
- Monte Carlo methods
- Gradient descent with statistical analysis
""")
print("=" * 60)

