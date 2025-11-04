"""
DAY 29-31: Sorting Algorithms
=================================

Topics Covered:
- Bubble Sort
- Selection Sort
- Insertion Sort
- Merge Sort
- Quick Sort
- Heap Sort
- All with time/space complexity analysis
"""

# ============================================================================
# BUBBLE SORT
# ============================================================================

def bubble_sort(arr):
    """
    Bubble Sort: Compare adjacent elements and swap if needed.
    
    Time Complexity: O(n²) - worst and average case
    Space Complexity: O(1) - in-place
    """
    arr = arr.copy()
    n = len(arr)
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        if not swapped:
            break  # Array is already sorted
    
    return arr

print("=" * 60)
print("BUBBLE SORT")
print("=" * 60)
arr = [64, 34, 25, 12, 22, 11, 90]
print(f"Original: {arr}")
print(f"Sorted: {bubble_sort(arr)}")
print("-" * 60)


# ============================================================================
# SELECTION SORT
# ============================================================================

def selection_sort(arr):
    """
    Selection Sort: Find minimum and place at beginning.
    
    Time Complexity: O(n²) - always
    Space Complexity: O(1) - in-place
    """
    arr = arr.copy()
    n = len(arr)
    
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    
    return arr

print("\nSELECTION SORT")
print("=" * 60)
arr = [64, 34, 25, 12, 22, 11, 90]
print(f"Original: {arr}")
print(f"Sorted: {selection_sort(arr)}")
print("-" * 60)


# ============================================================================
# INSERTION SORT
# ============================================================================

def insertion_sort(arr):
    """
    Insertion Sort: Build sorted array one element at a time.
    
    Time Complexity: O(n²) - worst case, O(n) - best case (already sorted)
    Space Complexity: O(1) - in-place
    """
    arr = arr.copy()
    
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        
        arr[j + 1] = key
    
    return arr

print("\nINSERTION SORT")
print("=" * 60)
arr = [64, 34, 25, 12, 22, 11, 90]
print(f"Original: {arr}")
print(f"Sorted: {insertion_sort(arr)}")
print("-" * 60)


# ============================================================================
# MERGE SORT
# ============================================================================

def merge_sort(arr):
    """
    Merge Sort: Divide and conquer algorithm.
    
    Time Complexity: O(n log n) - all cases
    Space Complexity: O(n) - additional array needed
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    """Merge two sorted arrays."""
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result

print("\nMERGE SORT")
print("=" * 60)
arr = [64, 34, 25, 12, 22, 11, 90]
print(f"Original: {arr}")
print(f"Sorted: {merge_sort(arr)}")
print("-" * 60)


# ============================================================================
# QUICK SORT
# ============================================================================

def quick_sort(arr):
    """
    Quick Sort: Divide and conquer with pivot.
    
    Time Complexity: O(n log n) - average, O(n²) - worst case
    Space Complexity: O(log n) - recursion stack
    """
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)

def quick_sort_in_place(arr, low=0, high=None):
    """
    Quick Sort: In-place version.
    
    Time Complexity: O(n log n) - average, O(n²) - worst case
    Space Complexity: O(log n) - recursion stack
    """
    if high is None:
        high = len(arr) - 1
    
    if low < high:
        pivot_idx = partition(arr, low, high)
        quick_sort_in_place(arr, low, pivot_idx - 1)
        quick_sort_in_place(arr, pivot_idx + 1, high)

def partition(arr, low, high):
    """Partition array around pivot."""
    pivot = arr[high]
    i = low - 1
    
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

print("\nQUICK SORT")
print("=" * 60)
arr = [64, 34, 25, 12, 22, 11, 90]
print(f"Original: {arr}")
print(f"Sorted: {quick_sort(arr)}")
arr_inplace = arr.copy()
quick_sort_in_place(arr_inplace)
print(f"In-place sorted: {arr_inplace}")
print("-" * 60)


# ============================================================================
# HEAP SORT
# ============================================================================

def heap_sort(arr):
    """
    Heap Sort: Use heap data structure.
    
    Time Complexity: O(n log n) - all cases
    Space Complexity: O(1) - in-place
    """
    arr = arr.copy()
    n = len(arr)
    
    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    
    # Extract elements from heap
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)
    
    return arr

def heapify(arr, n, i):
    """Heapify subtree rooted at index i."""
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    
    if left < n and arr[left] > arr[largest]:
        largest = left
    
    if right < n and arr[right] > arr[largest]:
        largest = right
    
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

print("\nHEAP SORT")
print("=" * 60)
arr = [64, 34, 25, 12, 22, 11, 90]
print(f"Original: {arr}")
print(f"Sorted: {heap_sort(arr)}")
print("-" * 60)


# ============================================================================
# COUNTING SORT
# ============================================================================

def counting_sort(arr):
    """
    Counting Sort: Sort integers with known range.
    
    Time Complexity: O(n + k) where k is range
    Space Complexity: O(k)
    """
    if not arr:
        return []
    
    max_val = max(arr)
    min_val = min(arr)
    range_val = max_val - min_val + 1
    
    count = [0] * range_val
    output = [0] * len(arr)
    
    # Count occurrences
    for num in arr:
        count[num - min_val] += 1
    
    # Modify count to store positions
    for i in range(1, len(count)):
        count[i] += count[i - 1]
    
    # Build output array
    for i in range(len(arr) - 1, -1, -1):
        output[count[arr[i] - min_val] - 1] = arr[i]
        count[arr[i] - min_val] -= 1
    
    return output

print("\nCOUNTING SORT")
print("=" * 60)
arr = [4, 2, 2, 8, 3, 3, 1]
print(f"Original: {arr}")
print(f"Sorted: {counting_sort(arr)}")
print("-" * 60)


# ============================================================================
# RADIX SORT
# ============================================================================

def radix_sort(arr):
    """
    Radix Sort: Sort by digits.
    
    Time Complexity: O(d * (n + k)) where d is digits, k is base
    Space Complexity: O(n + k)
    """
    if not arr:
        return []
    
    max_val = max(arr)
    exp = 1
    
    while max_val // exp > 0:
        counting_sort_by_digit(arr, exp)
        exp *= 10
    
    return arr

def counting_sort_by_digit(arr, exp):
    """Counting sort for specific digit."""
    n = len(arr)
    output = [0] * n
    count = [0] * 10
    
    # Count occurrences
    for i in range(n):
        index = (arr[i] // exp) % 10
        count[index] += 1
    
    # Modify count
    for i in range(1, 10):
        count[i] += count[i - 1]
    
    # Build output
    for i in range(n - 1, -1, -1):
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1
    
    # Copy back
    for i in range(n):
        arr[i] = output[i]

print("\nRADIX SORT")
print("=" * 60)
arr = [170, 45, 75, 90, 802, 24, 2, 66]
print(f"Original: {arr}")
sorted_arr = radix_sort(arr.copy())
print(f"Sorted: {sorted_arr}")
print("-" * 60)


# ============================================================================
# PERFORMANCE COMPARISON
# ============================================================================

print("\n" + "=" * 60)
print("SORTING ALGORITHM SUMMARY")
print("=" * 60)
print("""
Algorithm          | Time (Best) | Time (Average) | Time (Worst) | Space
-------------------|-------------|----------------|--------------|-------
Bubble Sort        | O(n)        | O(n²)          | O(n²)        | O(1)
Selection Sort     | O(n²)       | O(n²)          | O(n²)        | O(1)
Insertion Sort     | O(n)        | O(n²)          | O(n²)        | O(1)
Merge Sort         | O(n log n)  | O(n log n)     | O(n log n)   | O(n)
Quick Sort         | O(n log n)  | O(n log n)     | O(n²)        | O(log n)
Heap Sort          | O(n log n)  | O(n log n)     | O(n log n)   | O(1)
Counting Sort      | O(n + k)    | O(n + k)       | O(n + k)     | O(k)
Radix Sort         | O(d(n+k))   | O(d(n+k))      | O(d(n+k))    | O(n+k)
""")
print("=" * 60)

