"""
DAY 7-9: Functions & Modules - Recursion and Advanced Techniques
==================================================================

Topics Covered:
- Function definition and parameters
- Lambda functions
- Recursion
- Modules and packages
- DSA problems using functions and recursion
"""

# ============================================================================
# RECURSION: Fundamental DSA Concept
# ============================================================================

# Problem 1: Factorial using Recursion
def factorial(n):
    """
    Calculate factorial using recursion.
    
    Base case: n == 0 or n == 1
    Recursive case: n * factorial(n-1)
    
    Time Complexity: O(n)
    Space Complexity: O(n) - call stack
    """
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print("=" * 60)
print("RECURSION EXAMPLES")
print("=" * 60)
print(f"Factorial of 5: {factorial(5)}")
print(f"Factorial of 7: {factorial(7)}")
print("-" * 60)


# Problem 2: Fibonacci Sequence
def fibonacci(n):
    """
    Calculate nth Fibonacci number using recursion.
    
    Base case: n <= 1
    Recursive case: fibonacci(n-1) + fibonacci(n-2)
    
    Time Complexity: O(2^n) - inefficient
    Space Complexity: O(n)
    """
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Optimized version using memoization
def fibonacci_memo(n, memo={}):
    """
    Optimized Fibonacci using memoization (dynamic programming).
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]

print("\nFIBONACCI SEQUENCE")
print("=" * 60)
print("First 10 Fibonacci numbers:")
for i in range(10):
    print(f"F({i}) = {fibonacci_memo(i)}", end="  ")
print("\n" + "-" * 60)


# Problem 3: Binary Search (Recursive)
def binary_search_recursive(arr, target, left, right):
    """
    Binary search using recursion.
    
    Time Complexity: O(log n)
    Space Complexity: O(log n) - recursive call stack
    """
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search_recursive(arr, target, left, mid - 1)
    else:
        return binary_search_recursive(arr, target, mid + 1, right)

def binary_search(arr, target):
    """Wrapper function for binary search."""
    return binary_search_recursive(arr, target, 0, len(arr) - 1)

# Test binary search
sorted_arr = [1, 3, 5, 7, 9, 11, 13, 15]
target = 7
result = binary_search(sorted_arr, target)
print(f"\nBINARY SEARCH (RECURSIVE)")
print("=" * 60)
print(f"Array: {sorted_arr}")
print(f"Searching for {target}: Found at index {result}")
print("-" * 60)


# Problem 4: Power Function (Recursive)
def power(base, exponent):
    """
    Calculate base^exponent using recursion.
    
    Time Complexity: O(log n) using optimization
    Space Complexity: O(log n)
    """
    if exponent == 0:
        return 1
    if exponent < 0:
        return 1 / power(base, -exponent)
    
    # Optimization: x^n = (x^(n/2))^2 if n is even
    if exponent % 2 == 0:
        half_power = power(base, exponent // 2)
        return half_power * half_power
    else:
        return base * power(base, exponent - 1)

print(f"\nPOWER FUNCTION")
print("=" * 60)
print(f"2^10 = {power(2, 10)}")
print(f"3^5 = {power(3, 5)}")
print("-" * 60)


# Problem 5: Sum of Array (Recursive)
def array_sum_recursive(arr, index=0):
    """
    Calculate sum of array using recursion.
    
    Time Complexity: O(n)
    Space Complexity: O(n) - call stack
    """
    if index >= len(arr):
        return 0
    return arr[index] + array_sum_recursive(arr, index + 1)

arr = [1, 2, 3, 4, 5]
print(f"\nARRAY SUM (RECURSIVE)")
print("=" * 60)
print(f"Array: {arr}")
print(f"Sum: {array_sum_recursive(arr)}")
print("-" * 60)


# ============================================================================
# LAMBDA FUNCTIONS: Functional Programming
# ============================================================================

# Problem 6: Lambda Examples for DSA
print("\nLAMBDA FUNCTIONS")
print("=" * 60)

# Map: Apply function to all elements
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(f"Numbers: {numbers}")
print(f"Squared: {squared}")

# Filter: Filter elements based on condition
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {evens}")

# Reduce: Reduce array to single value
from functools import reduce
product = reduce(lambda x, y: x * y, numbers)
print(f"Product of all numbers: {product}")
print("-" * 60)


# ============================================================================
# RECURSION: Tree and List Traversal
# ============================================================================

# Problem 7: Reverse String (Recursive)
def reverse_string_recursive(s):
    """
    Reverse string using recursion.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if len(s) <= 1:
        return s
    return reverse_string_recursive(s[1:]) + s[0]

text = "python"
print(f"\nREVERSE STRING (RECURSIVE)")
print("=" * 60)
print(f"Original: {text}")
print(f"Reversed: {reverse_string_recursive(text)}")
print("-" * 60)


# Problem 8: Check Palindrome (Recursive)
def is_palindrome_recursive(s, left=0, right=None):
    """
    Check palindrome using recursion.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if right is None:
        right = len(s) - 1
    
    if left >= right:
        return True
    
    if s[left] != s[right]:
        return False
    
    return is_palindrome_recursive(s, left + 1, right - 1)

test_words = ["racecar", "hello", "level"]
print(f"\nPALINDROME CHECK (RECURSIVE)")
print("=" * 60)
for word in test_words:
    print(f"'{word}' is palindrome: {is_palindrome_recursive(word)}")
print("-" * 60)


# Problem 9: Tower of Hanoi
def tower_of_hanoi(n, source, destination, auxiliary):
    """
    Solve Tower of Hanoi puzzle using recursion.
    
    Time Complexity: O(2^n)
    Space Complexity: O(n)
    
    Args:
        n: Number of disks
        source: Source rod
        destination: Destination rod
        auxiliary: Auxiliary rod
    """
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    
    # Move n-1 disks from source to auxiliary
    tower_of_hanoi(n - 1, source, auxiliary, destination)
    
    # Move the largest disk from source to destination
    print(f"Move disk {n} from {source} to {destination}")
    
    # Move n-1 disks from auxiliary to destination
    tower_of_hanoi(n - 1, auxiliary, destination, source)

print(f"\nTOWER OF HANOI")
print("=" * 60)
print("Solution for 3 disks:")
tower_of_hanoi(3, 'A', 'C', 'B')
print("-" * 60)


# Problem 10: Permutations (Recursive)
def permutations(arr):
    """
    Generate all permutations of array using recursion.
    
    Time Complexity: O(n!)
    Space Complexity: O(n!)
    """
    if len(arr) <= 1:
        return [arr]
    
    result = []
    for i in range(len(arr)):
        rest = arr[:i] + arr[i+1:]
        for perm in permutations(rest):
            result.append([arr[i]] + perm)
    
    return result

arr = [1, 2, 3]
perms = permutations(arr)
print(f"\nPERMUTATIONS")
print("=" * 60)
print(f"Array: {arr}")
print(f"All permutations ({len(perms)}):")
for perm in perms:
    print(perm)
print("-" * 60)


# Problem 11: GCD (Greatest Common Divisor) - Euclidean Algorithm
def gcd(a, b):
    """
    Calculate GCD using Euclidean algorithm (recursive).
    
    Time Complexity: O(log min(a, b))
    Space Complexity: O(log min(a, b))
    """
    if b == 0:
        return a
    return gcd(b, a % b)

print(f"\nGCD (EUCLIDEAN ALGORITHM)")
print("=" * 60)
print(f"GCD(48, 18) = {gcd(48, 18)}")
print(f"GCD(56, 42) = {gcd(56, 42)}")
print("-" * 60)


# Problem 12: Count Digits (Recursive)
def count_digits(n):
    """
    Count number of digits using recursion.
    
    Time Complexity: O(log n)
    Space Complexity: O(log n)
    """
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)

print(f"\nCOUNT DIGITS (RECURSIVE)")
print("=" * 60)
print(f"Digits in 12345: {count_digits(12345)}")
print(f"Digits in 987: {count_digits(987)}")
print("-" * 60)

