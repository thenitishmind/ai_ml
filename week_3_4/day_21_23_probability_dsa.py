"""
DAY 21-23: Probability for DSA - Randomized Algorithms
========================================================

Topics Covered:
- Basic probability theory
- Conditional probability
- Bayes theorem
- Randomized algorithms
- Probability distributions
"""

import random
import math
from collections import Counter

# ============================================================================
# BASIC PROBABILITY FUNCTIONS
# ============================================================================

def probability_of_event(favorable_outcomes, total_outcomes):
    """
    Calculate probability of an event.
    
    P(A) = favorable_outcomes / total_outcomes
    """
    if total_outcomes == 0:
        return 0
    return favorable_outcomes / total_outcomes

def conditional_probability(p_a_and_b, p_b):
    """
    Calculate conditional probability P(A|B) = P(A and B) / P(B)
    """
    if p_b == 0:
        return 0
    return p_a_and_b / p_b

def bayes_theorem(p_b_given_a, p_a, p_b):
    """
    Bayes' theorem: P(A|B) = P(B|A) * P(A) / P(B)
    """
    if p_b == 0:
        return 0
    return (p_b_given_a * p_a) / p_b

print("=" * 60)
print("PROBABILITY CALCULATIONS")
print("=" * 60)

# Example: Probability of rolling even number on die
favorable = 3  # 2, 4, 6
total = 6
prob_even = probability_of_event(favorable, total)
print(f"Probability of rolling even number: {prob_even:.2f}")

# Example: Conditional probability
# P(Even | Number > 3) = P(Even and >3) / P(>3)
# P(Even and >3) = 2/6 (4, 6)
# P(>3) = 3/6 (4, 5, 6)
p_even_and_gt3 = 2/6
p_gt3 = 3/6
p_even_given_gt3 = conditional_probability(p_even_and_gt3, p_gt3)
print(f"P(Even | Number > 3) = {p_even_given_gt3:.2f}")
print("-" * 60)


# ============================================================================
# RANDOMIZED ALGORITHMS
# ============================================================================

# Problem 1: Randomized Quick Select (Find kth smallest)
def randomized_quick_select(arr, k):
    """
    Find kth smallest element using randomized partition.
    
    Expected Time Complexity: O(n)
    Worst Case: O(n²)
    """
    if len(arr) == 1:
        return arr[0]
    
    pivot = random.choice(arr)
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    if k <= len(left):
        return randomized_quick_select(left, k)
    elif k <= len(left) + len(middle):
        return pivot
    else:
        return randomized_quick_select(right, k - len(left) - len(middle))

print("\nRANDOMIZED QUICK SELECT")
print("=" * 60)
arr = [3, 2, 1, 5, 6, 4]
k = 3
kth_smallest = randomized_quick_select(arr.copy(), k)
print(f"Array: {arr}")
print(f"{k}th smallest element: {kth_smallest}")
sorted_arr = sorted(arr)
print(f"Verification (sorted): {sorted_arr}, {k}th = {sorted_arr[k-1]}")
print("-" * 60)


# Problem 2: Reservoir Sampling
def reservoir_sampling(stream, k):
    """
    Randomly sample k items from a stream of unknown size.
    
    Time Complexity: O(n) where n is stream size
    Space Complexity: O(k)
    """
    reservoir = []
    
    for i, item in enumerate(stream):
        if i < k:
            reservoir.append(item)
        else:
            # Randomly replace an element
            j = random.randint(0, i)
            if j < k:
                reservoir[j] = item
    
    return reservoir

print("\nRESERVOIR SAMPLING")
print("=" * 60)
stream = list(range(1, 101))  # Stream of 100 numbers
sample = reservoir_sampling(stream, 10)
print(f"Stream size: {len(stream)}")
print(f"Sample of 10: {sorted(sample)}")
print("-" * 60)


# Problem 3: Randomized Shuffle (Fisher-Yates)
def fisher_yates_shuffle(arr):
    """
    Randomly shuffle array using Fisher-Yates algorithm.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    arr = arr.copy()
    for i in range(len(arr) - 1, 0, -1):
        j = random.randint(0, i)
        arr[i], arr[j] = arr[j], arr[i]
    return arr

print("\nFISHER-YATES SHUFFLE")
print("=" * 60)
original = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
shuffled = fisher_yates_shuffle(original)
print(f"Original: {original}")
print(f"Shuffled: {shuffled}")
print("-" * 60)


# Problem 4: Monte Carlo Method for Pi
def monte_carlo_pi(num_samples):
    """
    Estimate π using Monte Carlo method.
    
    Time Complexity: O(n)
    """
    inside_circle = 0
    
    for _ in range(num_samples):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        if x**2 + y**2 <= 1:
            inside_circle += 1
    
    return 4 * inside_circle / num_samples

print("\nMONTE CARLO ESTIMATION OF π")
print("=" * 60)
for n in [1000, 10000, 100000]:
    pi_estimate = monte_carlo_pi(n)
    print(f"Samples: {n:6d}, π estimate: {pi_estimate:.6f}, Error: {abs(pi_estimate - math.pi):.6f}")
print(f"Actual π: {math.pi:.6f}")
print("-" * 60)


# Problem 5: Birthday Paradox Simulation
def birthday_paradox(num_people, num_simulations=1000):
    """
    Simulate birthday paradox: probability that two people share birthday.
    
    Time Complexity: O(num_simulations * num_people)
    """
    matches = 0
    
    for _ in range(num_simulations):
        birthdays = [random.randint(1, 365) for _ in range(num_people)]
        if len(birthdays) != len(set(birthdays)):
            matches += 1
    
    return matches / num_simulations

print("\nBIRTHDAY PARADOX")
print("=" * 60)
for n in [23, 30, 50]:
    prob = birthday_paradox(n)
    print(f"With {n} people, probability of shared birthday: {prob:.4f}")
print("-" * 60)


# ============================================================================
# PROBABILITY DISTRIBUTIONS
# ============================================================================

def binomial_coefficient(n, k):
    """Calculate C(n, k) = n! / (k! * (n-k)!)"""
    if k > n - k:
        k = n - k
    result = 1
    for i in range(k):
        result = result * (n - i) // (i + 1)
    return result

def binomial_probability(n, k, p):
    """
    Calculate binomial probability P(X = k) = C(n, k) * p^k * (1-p)^(n-k)
    """
    return binomial_coefficient(n, k) * (p ** k) * ((1 - p) ** (n - k))

print("\nBINOMIAL DISTRIBUTION")
print("=" * 60)
n, k, p = 10, 3, 0.5  # 10 trials, 3 successes, 50% probability
prob = binomial_probability(n, k, p)
print(f"P(X = {k}) in {n} trials with p = {p}: {prob:.4f}")
print("-" * 60)


# Problem 6: Expected Value Calculation
def expected_value(values, probabilities):
    """
    Calculate expected value E[X] = Σ(x * P(x))
    """
    if len(values) != len(probabilities):
        raise ValueError("Values and probabilities must have same length")
    
    return sum(value * prob for value, prob in zip(values, probabilities))

print("\nEXPECTED VALUE")
print("=" * 60)
# Dice roll: values 1-6, each with probability 1/6
dice_values = [1, 2, 3, 4, 5, 6]
dice_probs = [1/6] * 6
expected = expected_value(dice_values, dice_probs)
print(f"Dice roll expected value: {expected:.2f}")
print("-" * 60)


# Problem 7: Random Sampling with Weights
def weighted_random_choice(items, weights):
    """
    Randomly choose an item based on weights.
    
    Time Complexity: O(n) for setup, O(log n) per query
    """
    total_weight = sum(weights)
    r = random.uniform(0, total_weight)
    
    cumulative = 0
    for item, weight in zip(items, weights):
        cumulative += weight
        if r <= cumulative:
            return item
    
    return items[-1]  # Fallback

print("\nWEIGHTED RANDOM CHOICE")
print("=" * 60)
items = ['A', 'B', 'C', 'D']
weights = [1, 2, 3, 4]
print(f"Items: {items}")
print(f"Weights: {weights}")

# Simulate 1000 choices
counter = Counter()
for _ in range(1000):
    choice = weighted_random_choice(items, weights)
    counter[choice] += 1

print("\nSampling results (1000 samples):")
for item in items:
    print(f"{item}: {counter[item]} ({counter[item]/10:.1f}%)")
print("-" * 60)

