"""
DAY 18-20: Calculus Concepts for DSA - Optimization Algorithms
================================================================

Topics Covered:
- Derivatives and gradients
- Optimization algorithms (Gradient Descent)
- Rate of change in algorithms
- Finding maxima/minima
"""

import math

# ============================================================================
# GRADIENT DESCENT ALGORITHM
# ============================================================================

def gradient_descent_simple(function, derivative, start, learning_rate=0.1, iterations=100):
    """
    Simple gradient descent to find minimum.
    
    Args:
        function: Function to minimize
        derivative: Derivative of the function
        start: Starting point
        learning_rate: Step size
        iterations: Number of iterations
    
    Time Complexity: O(iterations)
    """
    x = start
    history = []
    
    for i in range(iterations):
        grad = derivative(x)
        x = x - learning_rate * grad
        history.append((x, function(x)))
    
    return x, history

print("=" * 60)
print("GRADIENT DESCENT")
print("=" * 60)

# Example: Minimize f(x) = x^2 - 4x + 3
def f(x):
    return x**2 - 4*x + 3

def f_prime(x):
    return 2*x - 4

minimum, history = gradient_descent_simple(f, f_prime, start=5, learning_rate=0.1, iterations=50)
print(f"Function: f(x) = x² - 4x + 3")
print(f"Found minimum at x = {minimum:.4f}")
print(f"Function value at minimum: {f(minimum):.4f}")
print(f"Theoretical minimum: x = 2, f(2) = {f(2)}")
print("-" * 60)


# ============================================================================
# NUMERICAL DIFFERENTIATION
# ============================================================================

def numerical_derivative(f, x, h=1e-5):
    """
    Calculate derivative numerically using definition.
    
    f'(x) ≈ (f(x+h) - f(x)) / h
    """
    return (f(x + h) - f(x)) / h

def numerical_gradient_2d(f, x, y, h=1e-5):
    """
    Calculate gradient (partial derivatives) for 2D function.
    """
    df_dx = (f(x + h, y) - f(x, y)) / h
    df_dy = (f(x, y + h) - f(x, y)) / h
    return (df_dx, df_dy)

print("\nNUMERICAL DERIVATIVE")
print("=" * 60)
def g(x):
    return x**3 - 3*x + 1

x_val = 2
analytical = 3 * x_val**2 - 3  # 3x² - 3
numerical = numerical_derivative(g, x_val)
print(f"Function: g(x) = x³ - 3x + 1")
print(f"At x = {x_val}:")
print(f"Analytical derivative: {analytical:.6f}")
print(f"Numerical derivative: {numerical:.6f}")
print("-" * 60)


# ============================================================================
# FINDING LOCAL MAXIMA/MINIMA
# ============================================================================

def find_local_extrema(f, start, end, step=0.01):
    """
    Find local maxima and minima in given range.
    
    Time Complexity: O((end-start)/step)
    """
    local_maxima = []
    local_minima = []
    
    x = start
    while x <= end:
        # Check if point is local extremum
        if x > start + step and x < end - step:
            prev_val = f(x - step)
            curr_val = f(x)
            next_val = f(x + step)
            
            if curr_val > prev_val and curr_val > next_val:
                local_maxima.append((x, curr_val))
            elif curr_val < prev_val and curr_val < next_val:
                local_minima.append((x, curr_val))
        
        x += step
    
    return local_maxima, local_minima

print("\nFINDING LOCAL EXTREMA")
print("=" * 60)
def h(x):
    return x**4 - 8*x**2 + 16  # Multiple local extrema

maxima, minima = find_local_extrema(h, -3, 3, 0.1)
print(f"Function: h(x) = x⁴ - 8x² + 16")
print(f"Local maxima: {maxima}")
print(f"Local minima: {minima}")
print("-" * 60)


# ============================================================================
# NEWTON'S METHOD FOR ROOT FINDING
# ============================================================================

def newton_method(f, f_prime, initial_guess, tolerance=1e-6, max_iterations=100):
    """
    Newton's method to find root of function.
    
    x_new = x_old - f(x) / f'(x)
    
    Time Complexity: O(max_iterations) per root
    """
    x = initial_guess
    iterations = 0
    
    while abs(f(x)) > tolerance and iterations < max_iterations:
        if abs(f_prime(x)) < 1e-10:
            raise ValueError("Derivative too small, method fails")
        x = x - f(x) / f_prime(x)
        iterations += 1
    
    return x, iterations

print("\nNEWTON'S METHOD")
print("=" * 60)
def p(x):
    return x**2 - 4

def p_prime(x):
    return 2*x

root, iters = newton_method(p, p_prime, initial_guess=3)
print(f"Function: p(x) = x² - 4")
print(f"Found root at x = {root:.6f} in {iters} iterations")
print(f"Theoretical root: x = 2")
print("-" * 60)


# ============================================================================
# OPTIMIZATION: FINDING BEST PARAMETERS
# ============================================================================

def optimize_linear_regression(X, y, learning_rate=0.01, iterations=1000):
    """
    Optimize linear regression using gradient descent.
    
    Cost function: J(θ) = (1/2m) * Σ(h(x) - y)²
    where h(x) = θ₀ + θ₁x
    
    Time Complexity: O(iterations * n)
    """
    m = len(y)
    theta0, theta1 = 0, 0  # Initial parameters
    
    for _ in range(iterations):
        predictions = [theta0 + theta1 * x for x in X]
        
        # Calculate gradients
        dtheta0 = (1/m) * sum(predictions[i] - y[i] for i in range(m))
        dtheta1 = (1/m) * sum((predictions[i] - y[i]) * X[i] for i in range(m))
        
        # Update parameters
        theta0 = theta0 - learning_rate * dtheta0
        theta1 = theta1 - learning_rate * dtheta1
    
    return theta0, theta1

print("\nLINEAR REGRESSION OPTIMIZATION")
print("=" * 60)
# Simple example: y = 2 + 3x with some noise
X_train = [1, 2, 3, 4, 5]
y_train = [5, 8, 11, 14, 17]  # Approximately 2 + 3*x

theta0, theta1 = optimize_linear_regression(X_train, y_train)
print(f"Data points: {list(zip(X_train, y_train))}")
print(f"Learned parameters: θ₀ = {theta0:.2f}, θ₁ = {theta1:.2f}")
print(f"Model: y = {theta0:.2f} + {theta1:.2f}*x")
print("-" * 60)


# ============================================================================
# RATE OF CHANGE IN ARRAYS
# ============================================================================

def calculate_rate_of_change(values):
    """
    Calculate rate of change (derivative) of array values.
    
    Returns array of differences (rate of change).
    """
    if len(values) < 2:
        return []
    
    rates = []
    for i in range(1, len(values)):
        rates.append(values[i] - values[i-1])
    
    return rates

def find_inflection_points(values):
    """
    Find inflection points where rate of change changes direction.
    """
    rates = calculate_rate_of_change(values)
    inflection_points = []
    
    for i in range(1, len(rates)):
        # Check if rate of change switches sign
        if (rates[i] > 0 and rates[i-1] < 0) or (rates[i] < 0 and rates[i-1] > 0):
            inflection_points.append(i)
    
    return inflection_points

print("\nRATE OF CHANGE IN ARRAYS")
print("=" * 60)
stock_prices = [100, 102, 105, 103, 107, 110, 108, 112]
rates = calculate_rate_of_change(stock_prices)
inflections = find_inflection_points(stock_prices)
print(f"Prices: {stock_prices}")
print(f"Rate of change: {rates}")
print(f"Inflection points (indices): {inflections}")
print("-" * 60)


# ============================================================================
# INTEGRATION: AREA UNDER CURVE (NUMERICAL)
# ============================================================================

def trapezoidal_rule(f, a, b, n=1000):
    """
    Approximate integral using trapezoidal rule.
    
    ∫[a to b] f(x)dx ≈ (b-a)/(2n) * [f(a) + 2Σf(x_i) + f(b)]
    
    Time Complexity: O(n)
    """
    h = (b - a) / n
    integral = (f(a) + f(b)) / 2
    
    for i in range(1, n):
        x = a + i * h
        integral += f(x)
    
    return integral * h

def simpson_rule(f, a, b, n=1000):
    """
    Approximate integral using Simpson's rule (more accurate).
    
    Time Complexity: O(n)
    """
    if n % 2 != 0:
        n += 1  # n must be even
    
    h = (b - a) / n
    integral = f(a) + f(b)
    
    for i in range(1, n):
        x = a + i * h
        if i % 2 == 0:
            integral += 2 * f(x)
        else:
            integral += 4 * f(x)
    
    return integral * h / 3

print("\nNUMERICAL INTEGRATION")
print("=" * 60)
def integrate_function(x):
    return x**2  # f(x) = x²

a, b = 0, 2
trapezoidal_result = trapezoidal_rule(integrate_function, a, b)
simpson_result = simpson_rule(integrate_function, a, b)
theoretical = (b**3 - a**3) / 3  # ∫x²dx = x³/3

print(f"Function: f(x) = x²")
print(f"Integral from {a} to {b}:")
print(f"Trapezoidal rule: {trapezoidal_result:.6f}")
print(f"Simpson's rule: {simpson_result:.6f}")
print(f"Theoretical value: {theoretical:.6f}")
print("-" * 60)

