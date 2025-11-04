"""
DAY 24-26: Statistics for DSA - Statistical Analysis Algorithms
========================================================================

Topics Covered:
- Mean, median, mode
- Variance and standard deviation
- Distributions (normal, binomial)
- Statistical analysis algorithms
"""

import math
from collections import Counter
from typing import List

# ============================================================================
# BASIC STATISTICAL MEASURES
# ============================================================================

def calculate_mean(data):
    """
    Calculate arithmetic mean (average).
    
    Time Complexity: O(n)
    """
    if not data:
        return None
    return sum(data) / len(data)

def calculate_median(data):
    """
    Calculate median (middle value).
    
    Time Complexity: O(n log n) due to sorting
    """
    if not data:
        return None
    
    sorted_data = sorted(data)
    n = len(sorted_data)
    
    if n % 2 == 0:
        return (sorted_data[n//2 - 1] + sorted_data[n//2]) / 2
    else:
        return sorted_data[n//2]

def calculate_mode(data):
    """
    Calculate mode (most frequent value).
    
    Time Complexity: O(n)
    """
    if not data:
        return None
    
    counter = Counter(data)
    max_count = max(counter.values())
    modes = [num for num, count in counter.items() if count == max_count]
    
    return modes[0] if len(modes) == 1 else modes

print("=" * 60)
print("BASIC STATISTICAL MEASURES")
print("=" * 60)
data = [1, 2, 3, 4, 5, 5, 6, 7, 8, 9]
print(f"Data: {data}")
print(f"Mean: {calculate_mean(data):.2f}")
print(f"Median: {calculate_median(data)}")
print(f"Mode: {calculate_mode(data)}")
print("-" * 60)


# ============================================================================
# VARIANCE AND STANDARD DEVIATION
# ============================================================================

def calculate_variance(data, sample=True):
    """
    Calculate variance.
    
    Sample variance: s² = Σ(x - μ)² / (n-1)
    Population variance: σ² = Σ(x - μ)² / n
    
    Time Complexity: O(n)
    """
    if not data or len(data) < 2:
        return None
    
    mean = calculate_mean(data)
    n = len(data)
    divisor = n - 1 if sample else n
    
    variance = sum((x - mean) ** 2 for x in data) / divisor
    return variance

def calculate_standard_deviation(data, sample=True):
    """
    Calculate standard deviation (square root of variance).
    
    Time Complexity: O(n)
    """
    variance = calculate_variance(data, sample)
    if variance is None:
        return None
    return math.sqrt(variance)

print("\nVARIANCE AND STANDARD DEVIATION")
print("=" * 60)
test_data = [10, 12, 14, 16, 18, 20]
print(f"Data: {test_data}")
print(f"Mean: {calculate_mean(test_data):.2f}")
print(f"Variance (sample): {calculate_variance(test_data, sample=True):.2f}")
print(f"Standard Deviation (sample): {calculate_standard_deviation(test_data, sample=True):.2f}")
print(f"Variance (population): {calculate_variance(test_data, sample=False):.2f}")
print("-" * 60)


# ============================================================================
# PERCENTILES AND QUARTILES
# ============================================================================

def calculate_percentile(data, percentile):
    """
    Calculate percentile value.
    
    Time Complexity: O(n log n) due to sorting
    """
    if not data:
        return None
    
    sorted_data = sorted(data)
    n = len(sorted_data)
    index = (percentile / 100) * (n - 1)
    
    if index.is_integer():
        return sorted_data[int(index)]
    else:
        lower = sorted_data[int(index)]
        upper = sorted_data[int(index) + 1]
        return lower + (upper - lower) * (index - int(index))

def calculate_quartiles(data):
    """
    Calculate Q1 (25th), Q2 (50th/median), Q3 (75th) percentiles.
    
    Time Complexity: O(n log n)
    """
    return {
        'Q1': calculate_percentile(data, 25),
        'Q2': calculate_percentile(data, 50),
        'Q3': calculate_percentile(data, 75)
    }

print("\nPERCENTILES AND QUARTILES")
print("=" * 60)
data_set = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
print(f"Data: {data_set}")
quartiles = calculate_quartiles(data_set)
print(f"Q1 (25th percentile): {quartiles['Q1']}")
print(f"Q2 (50th percentile/median): {quartiles['Q2']}")
print(f"Q3 (75th percentile): {quartiles['Q3']}")
print("-" * 60)


# ============================================================================
# CORRELATION AND COVARIANCE
# ============================================================================

def calculate_covariance(x, y):
    """
    Calculate covariance between two datasets.
    
    Cov(X,Y) = E[(X - μx)(Y - μy)]
    
    Time Complexity: O(n)
    """
    if len(x) != len(y):
        raise ValueError("Datasets must have same length")
    
    n = len(x)
    mean_x = calculate_mean(x)
    mean_y = calculate_mean(y)
    
    covariance = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n)) / (n - 1)
    return covariance

def calculate_correlation(x, y):
    """
    Calculate Pearson correlation coefficient.
    
    r = Cov(X,Y) / (σx * σy)
    
    Time Complexity: O(n)
    """
    if len(x) != len(y):
        raise ValueError("Datasets must have same length")
    
    cov = calculate_covariance(x, y)
    std_x = calculate_standard_deviation(x)
    std_y = calculate_standard_deviation(y)
    
    if std_x == 0 or std_y == 0:
        return 0
    
    return cov / (std_x * std_y)

print("\nCORRELATION AND COVARIANCE")
print("=" * 60)
x_data = [1, 2, 3, 4, 5]
y_data = [2, 4, 6, 8, 10]  # Perfect positive correlation
cov = calculate_covariance(x_data, y_data)
corr = calculate_correlation(x_data, y_data)
print(f"X: {x_data}")
print(f"Y: {y_data}")
print(f"Covariance: {cov:.2f}")
print(f"Correlation: {corr:.2f}")
print("-" * 60)


# ============================================================================
# Z-SCORE AND NORMALIZATION
# ============================================================================

def calculate_z_scores(data):
    """
    Calculate z-scores (standardization).
    
    z = (x - μ) / σ
    
    Time Complexity: O(n)
    """
    if not data:
        return []
    
    mean = calculate_mean(data)
    std = calculate_standard_deviation(data)
    
    if std == 0:
        return [0] * len(data)
    
    return [(x - mean) / std for x in data]

def normalize_data(data, min_val=0, max_val=1):
    """
    Normalize data to range [min_val, max_val].
    
    Time Complexity: O(n)
    """
    if not data:
        return []
    
    data_min = min(data)
    data_max = max(data)
    
    if data_max == data_min:
        return [min_val] * len(data)
    
    return [min_val + (x - data_min) * (max_val - min_val) / (data_max - data_min) 
            for x in data]

print("\nZ-SCORES AND NORMALIZATION")
print("=" * 60)
raw_data = [10, 20, 30, 40, 50]
z_scores = calculate_z_scores(raw_data)
normalized = normalize_data(raw_data)
print(f"Raw data: {raw_data}")
print(f"Z-scores: {[f'{z:.2f}' for z in z_scores]}")
print(f"Normalized [0, 1]: {[f'{n:.2f}' for n in normalized]}")
print("-" * 60)


# ============================================================================
# OUTLIER DETECTION
# ============================================================================

def detect_outliers_iqr(data):
    """
    Detect outliers using Interquartile Range (IQR) method.
    
    Outlier if: x < Q1 - 1.5*IQR or x > Q3 + 1.5*IQR
    
    Time Complexity: O(n log n)
    """
    quartiles = calculate_quartiles(data)
    Q1 = quartiles['Q1']
    Q3 = quartiles['Q3']
    IQR = Q3 - Q1
    
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = [x for x in data if x < lower_bound or x > upper_bound]
    return outliers, lower_bound, upper_bound

def detect_outliers_zscore(data, threshold=3):
    """
    Detect outliers using Z-score method.
    
    Outlier if |z-score| > threshold
    
    Time Complexity: O(n)
    """
    z_scores = calculate_z_scores(data)
    outliers = [data[i] for i, z in enumerate(z_scores) if abs(z) > threshold]
    return outliers

print("\nOUTLIER DETECTION")
print("=" * 60)
data_with_outliers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 100]  # 100 is outlier
iqr_outliers, lower, upper = detect_outliers_iqr(data_with_outliers)
zscore_outliers = detect_outliers_zscore(data_with_outliers)
print(f"Data: {data_with_outliers}")
print(f"IQR outliers: {iqr_outliers} (bounds: [{lower:.2f}, {upper:.2f}])")
print(f"Z-score outliers (threshold=3): {zscore_outliers}")
print("-" * 60)


# ============================================================================
# MOVING AVERAGE
# ============================================================================

def moving_average(data, window_size):
    """
    Calculate moving average (rolling mean).
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if window_size > len(data):
        return []
    
    result = []
    for i in range(len(data) - window_size + 1):
        window = data[i:i + window_size]
        result.append(calculate_mean(window))
    
    return result

print("\nMOVING AVERAGE")
print("=" * 60)
time_series = [10, 12, 14, 16, 18, 20, 22, 24, 26, 28]
window = 3
ma = moving_average(time_series, window)
print(f"Time series: {time_series}")
print(f"Moving average (window={window}): {[f'{x:.2f}' for x in ma]}")
print("-" * 60)


# ============================================================================
# FREQUENCY DISTRIBUTION
# ============================================================================

def frequency_distribution(data, bins=10):
    """
    Create frequency distribution (histogram-like).
    
    Time Complexity: O(n)
    """
    if not data:
        return {}
    
    min_val = min(data)
    max_val = max(data)
    bin_width = (max_val - min_val) / bins
    
    freq_dist = {}
    for i in range(bins):
        bin_start = min_val + i * bin_width
        bin_end = min_val + (i + 1) * bin_width
        freq_dist[f"[{bin_start:.2f}, {bin_end:.2f})"] = 0
    
    for value in data:
        if value == max_val:
            bin_idx = bins - 1
        else:
            bin_idx = int((value - min_val) / bin_width)
        bin_start = min_val + bin_idx * bin_width
        bin_end = min_val + (bin_idx + 1) * bin_width
        freq_dist[f"[{bin_start:.2f}, {bin_end:.2f})"] += 1
    
    return freq_dist

print("\nFREQUENCY DISTRIBUTION")
print("=" * 60)
sample_data = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 5]
freq_dist = frequency_distribution(sample_data, bins=5)
print(f"Data: {sample_data}")
print("Frequency distribution:")
for bin_range, count in freq_dist.items():
    print(f"{bin_range}: {count}")
print("-" * 60)

