"""
DAY 1-3: Python Basics & DSA Fundamentals
===========================================

Topics Covered:
- Variables, data types, operators
- Conditional statements (if/else)
- Loops (for, while)
- Basic problem-solving patterns

This file contains DSA problems solved using Python basics.
"""

# ============================================================================
# PROBLEM 1: Find Maximum and Minimum in Array
# ============================================================================
def find_max_min(arr):
    """
    Find maximum and minimum elements in an array using basic loops.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not arr:
        return None, None
    
    max_val = arr[0]
    min_val = arr[0]
    
    for num in arr:
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num
    
    return max_val, min_val

# Test the function
test_array = [3, 7, 1, 9, 4, 6, 2]
max_val, min_val = find_max_min(test_array)
print(f"Array: {test_array}")
print(f"Maximum: {max_val}, Minimum: {min_val}")
print("-" * 60)


# ============================================================================
# PROBLEM 2: Linear Search Algorithm
# ============================================================================
def linear_search(arr, target):
    """
    Search for a target element in an array.
    
    Time Complexity: O(n) - worst case
    Space Complexity: O(1)
    """
    for i, element in enumerate(arr):
        if element == target:
            return i  # Return index if found
    return -1  # Return -1 if not found

# Test linear search
arr = [10, 20, 30, 40, 50]
target = 30
result = linear_search(arr, target)
print(f"Searching for {target} in {arr}")
print(f"Found at index: {result}")
print("-" * 60)


# ============================================================================
# PROBLEM 3: Count Even and Odd Numbers
# ============================================================================
def count_even_odd(arr):
    """
    Count even and odd numbers in an array using conditionals.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    even_count = 0
    odd_count = 0
    
    for num in arr:
        if num % 2 == 0:  # Even number condition
            even_count += 1
        else:  # Odd number condition
            odd_count += 1
    
    return even_count, odd_count

# Test the function
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
even, odd = count_even_odd(numbers)
print(f"Numbers: {numbers}")
print(f"Even count: {even}, Odd count: {odd}")
print("-" * 60)


# ============================================================================
# PROBLEM 4: Sum of Array Elements
# ============================================================================
def array_sum(arr):
    """
    Calculate sum of all elements in array.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    total = 0
    for num in arr:
        total += num
    return total

# Test the function
test_arr = [1, 2, 3, 4, 5]
print(f"Array: {test_arr}")
print(f"Sum: {array_sum(test_arr)}")
print("-" * 60)


# ============================================================================
# PROBLEM 5: Reverse an Array
# ============================================================================
def reverse_array(arr):
    """
    Reverse an array using two-pointer approach.
    
    Time Complexity: O(n)
    Space Complexity: O(1) - in-place reversal
    """
    left = 0
    right = len(arr) - 1
    
    while left < right:
        # Swap elements
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    
    return arr

# Test reverse array
original = [1, 2, 3, 4, 5]
reversed_arr = reverse_array(original.copy())
print(f"Original: {original}")
print(f"Reversed: {reversed_arr}")
print("-" * 60)


# ============================================================================
# PROBLEM 6: Find Duplicate Elements
# ============================================================================
def find_duplicates(arr):
    """
    Find all duplicate elements in an array.
    
    Time Complexity: O(n)
    Space Complexity: O(n) - for storing duplicates
    """
    seen = {}
    duplicates = []
    
    for num in arr:
        if num in seen:
            if num not in duplicates:
                duplicates.append(num)
        else:
            seen[num] = True
    
    return duplicates

# Test find duplicates
test_data = [1, 2, 3, 2, 4, 3, 5, 6, 1]
dups = find_duplicates(test_data)
print(f"Array: {test_data}")
print(f"Duplicates: {dups}")
print("-" * 60)


# ============================================================================
# PROBLEM 7: Check if Array is Sorted
# ============================================================================
def is_sorted(arr):
    """
    Check if array is sorted in ascending order.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True

# Test is sorted
sorted_arr = [1, 2, 3, 4, 5]
unsorted_arr = [1, 3, 2, 4, 5]
print(f"Array {sorted_arr} is sorted: {is_sorted(sorted_arr)}")
print(f"Array {unsorted_arr} is sorted: {is_sorted(unsorted_arr)}")
print("-" * 60)


# ============================================================================
# PROBLEM 8: Find Second Largest Element
# ============================================================================
def find_second_largest(arr):
    """
    Find second largest element in array.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if len(arr) < 2:
        return None
    
    largest = float('-inf')
    second_largest = float('-inf')
    
    for num in arr:
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest and num != largest:
            second_largest = num
    
    return second_largest if second_largest != float('-inf') else None

# Test second largest
test_nums = [10, 20, 30, 25, 15]
print(f"Array: {test_nums}")
print(f"Second largest: {find_second_largest(test_nums)}")
print("-" * 60)

