"""
DAY 32-34: Searching Algorithms
==================================

Topics Covered:
- Linear Search
- Binary Search
- Ternary Search
- Jump Search
- Interpolation Search
- Exponential Search
"""

# ============================================================================
# LINEAR SEARCH
# ============================================================================

def linear_search(arr, target):
    """
    Linear Search: Search sequentially.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    for i, element in enumerate(arr):
        if element == target:
            return i
    return -1

def linear_search_all(arr, target):
    """Find all occurrences of target."""
    indices = []
    for i, element in enumerate(arr):
        if element == target:
            indices.append(i)
    return indices

print("=" * 60)
print("LINEAR SEARCH")
print("=" * 60)
arr = [10, 20, 30, 40, 50, 60]
target = 40
print(f"Array: {arr}")
print(f"Searching for {target}: Found at index {linear_search(arr, target)}")

arr_with_dups = [10, 20, 30, 20, 40, 20]
target = 20
print(f"\nArray with duplicates: {arr_with_dups}")
print(f"Searching for {target}: Found at indices {linear_search_all(arr_with_dups, target)}")
print("-" * 60)


# ============================================================================
# BINARY SEARCH
# ============================================================================

def binary_search_iterative(arr, target):
    """
    Binary Search: Iterative version (requires sorted array).
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1

def binary_search_recursive(arr, target, left=0, right=None):
    """
    Binary Search: Recursive version.
    
    Time Complexity: O(log n)
    Space Complexity: O(log n) - recursion stack
    """
    if right is None:
        right = len(arr) - 1
    
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)

def binary_search_first_occurrence(arr, target):
    """Find first occurrence of target."""
    left, right = 0, len(arr) - 1
    result = -1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            result = mid
            right = mid - 1  # Continue searching left
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return result

def binary_search_last_occurrence(arr, target):
    """Find last occurrence of target."""
    left, right = 0, len(arr) - 1
    result = -1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            result = mid
            left = mid + 1  # Continue searching right
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return result

print("\nBINARY SEARCH")
print("=" * 60)
sorted_arr = [10, 20, 30, 40, 50, 60, 70]
target = 40
print(f"Sorted array: {sorted_arr}")
print(f"Searching for {target}:")
print(f"Iterative: Found at index {binary_search_iterative(sorted_arr, target)}")
print(f"Recursive: Found at index {binary_search_recursive(sorted_arr, target)}")

arr_with_dups = [1, 2, 2, 2, 3, 4, 5]
target = 2
print(f"\nArray with duplicates: {arr_with_dups}")
print(f"Searching for {target}:")
print(f"First occurrence: {binary_search_first_occurrence(arr_with_dups, target)}")
print(f"Last occurrence: {binary_search_last_occurrence(arr_with_dups, target)}")
print("-" * 60)


# ============================================================================
# TERNARY SEARCH
# ============================================================================

def ternary_search(arr, target):
    """
    Ternary Search: Divide array into 3 parts.
    
    Time Complexity: O(log₃ n) ≈ O(log n)
    Space Complexity: O(1)
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid1 = left + (right - left) // 3
        mid2 = right - (right - left) // 3
        
        if arr[mid1] == target:
            return mid1
        if arr[mid2] == target:
            return mid2
        
        if target < arr[mid1]:
            right = mid1 - 1
        elif target > arr[mid2]:
            left = mid2 + 1
        else:
            left = mid1 + 1
            right = mid2 - 1
    
    return -1

print("\nTERNARY SEARCH")
print("=" * 60)
sorted_arr = [10, 20, 30, 40, 50, 60, 70, 80, 90]
target = 50
print(f"Sorted array: {sorted_arr}")
print(f"Searching for {target}: Found at index {ternary_search(sorted_arr, target)}")
print("-" * 60)


# ============================================================================
# JUMP SEARCH
# ============================================================================

def jump_search(arr, target):
    """
    Jump Search: Jump ahead by fixed steps, then linear search.
    
    Optimal step size: √n
    Time Complexity: O(√n)
    Space Complexity: O(1)
    """
    n = len(arr)
    step = int(n ** 0.5)
    prev = 0
    
    # Find block where element may be present
    while arr[min(step, n) - 1] < target:
        prev = step
        step += int(n ** 0.5)
        if prev >= n:
            return -1
    
    # Linear search in block
    while arr[prev] < target:
        prev += 1
        if prev == min(step, n):
            return -1
    
    if arr[prev] == target:
        return prev
    
    return -1

print("\nJUMP SEARCH")
print("=" * 60)
sorted_arr = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]
target = 55
print(f"Sorted array: {sorted_arr}")
print(f"Searching for {target}: Found at index {jump_search(sorted_arr, target)}")
print("-" * 60)


# ============================================================================
# INTERPOLATION SEARCH
# ============================================================================

def interpolation_search(arr, target):
    """
    Interpolation Search: Improved binary search for uniformly distributed data.
    
    Uses formula: pos = low + ((target - arr[low]) * (high - low)) // (arr[high] - arr[low])
    
    Time Complexity: O(log log n) average, O(n) worst case
    Space Complexity: O(1)
    """
    left, right = 0, len(arr) - 1
    
    while left <= right and arr[left] <= target <= arr[right]:
        if left == right:
            if arr[left] == target:
                return left
            return -1
        
        # Calculate position using interpolation formula
        pos = left + ((target - arr[left]) * (right - left)) // (arr[right] - arr[left])
        
        if arr[pos] == target:
            return pos
        elif arr[pos] < target:
            left = pos + 1
        else:
            right = pos - 1
    
    return -1

print("\nINTERPOLATION SEARCH")
print("=" * 60)
sorted_arr = [10, 12, 13, 16, 18, 19, 20, 21, 22, 23, 24, 33, 35, 42, 47]
target = 18
print(f"Sorted array: {sorted_arr}")
print(f"Searching for {target}: Found at index {interpolation_search(sorted_arr, target)}")
print("-" * 60)


# ============================================================================
# EXPONENTIAL SEARCH
# ============================================================================

def exponential_search(arr, target):
    """
    Exponential Search: Find range, then binary search.
    
    Time Complexity: O(log i) where i is position of target
    Space Complexity: O(1)
    """
    n = len(arr)
    
    if arr[0] == target:
        return 0
    
    # Find range for binary search
    i = 1
    while i < n and arr[i] <= target:
        i *= 2
    
    # Binary search in range
    left = i // 2
    right = min(i, n - 1)
    
    return binary_search_recursive(arr, target, left, right)

print("\nEXPONENTIAL SEARCH")
print("=" * 60)
sorted_arr = [2, 3, 4, 10, 40, 50, 60, 70, 80, 90, 100]
target = 40
print(f"Sorted array: {sorted_arr}")
print(f"Searching for {target}: Found at index {exponential_search(sorted_arr, target)}")
print("-" * 60)


# ============================================================================
# SEARCHING IN 2D MATRIX
# ============================================================================

def search_in_2d_matrix(matrix, target):
    """
    Search in 2D matrix where each row and column is sorted.
    
    Time Complexity: O(m + n) where m, n are dimensions
    Space Complexity: O(1)
    """
    if not matrix:
        return False
    
    rows, cols = len(matrix), len(matrix[0])
    row, col = 0, cols - 1
    
    while row < rows and col >= 0:
        if matrix[row][col] == target:
            return True
        elif matrix[row][col] > target:
            col -= 1
        else:
            row += 1
    
    return False

print("\nSEARCH IN 2D MATRIX")
print("=" * 60)
matrix = [
    [1, 4, 7, 11],
    [2, 5, 8, 12],
    [3, 6, 9, 16],
    [10, 13, 14, 17]
]
target = 5
print("Matrix:")
for row in matrix:
    print(row)
print(f"Searching for {target}: {search_in_2d_matrix(matrix, target)}")
print("-" * 60)


# ============================================================================
# PERFORMANCE COMPARISON
# ============================================================================

print("\n" + "=" * 60)
print("SEARCHING ALGORITHM SUMMARY")
print("=" * 60)
print("""
Algorithm          | Time (Best) | Time (Average) | Time (Worst) | Space
-------------------|-------------|----------------|--------------|-------
Linear Search      | O(1)        | O(n)          | O(n)         | O(1)
Binary Search      | O(1)        | O(log n)      | O(log n)     | O(1)
Ternary Search     | O(1)        | O(log₃ n)     | O(log₃ n)    | O(1)
Jump Search        | O(√n)      | O(√n)         | O(√n)        | O(1)
Interpolation      | O(1)        | O(log log n)  | O(n)         | O(1)
Exponential        | O(1)        | O(log i)      | O(log i)     | O(1)

Note: Most search algorithms require sorted array except linear search.
""")
print("=" * 60)

