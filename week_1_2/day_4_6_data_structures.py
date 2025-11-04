"""
DAY 4-6: Data Structures - Lists, Tuples, Sets, Dictionaries
==============================================================

Topics Covered:
- Lists, tuples, sets, dictionaries
- List comprehensions
- String operations
- DSA problems using these structures
"""

# ============================================================================
# LISTS: Dynamic Arrays
# ============================================================================

# Problem 1: Implement Dynamic Array Operations
class DynamicArray:
    """
    A simple implementation of dynamic array (similar to Python list).
    
    Operations:
    - Append: O(1) amortized
    - Get: O(1)
    - Insert: O(n)
    - Delete: O(n)
    """
    def __init__(self):
        self.capacity = 2  # Initial capacity
        self.size = 0
        self.data = [None] * self.capacity
    
    def append(self, value):
        """Add element to the end."""
        if self.size >= self.capacity:
            self._resize()
        self.data[self.size] = value
        self.size += 1
    
    def _resize(self):
        """Double the capacity when full."""
        self.capacity *= 2
        new_data = [None] * self.capacity
        for i in range(self.size):
            new_data[i] = self.data[i]
        self.data = new_data
    
    def get(self, index):
        """Get element at index."""
        if 0 <= index < self.size:
            return self.data[index]
        raise IndexError("Index out of range")
    
    def __str__(self):
        return str([self.data[i] for i in range(self.size)])

# Test DynamicArray
print("=" * 60)
print("DYNAMIC ARRAY IMPLEMENTATION")
print("=" * 60)
dyn_arr = DynamicArray()
for i in range(5):
    dyn_arr.append(i * 10)
print(f"Dynamic Array: {dyn_arr}")
print(f"Get index 2: {dyn_arr.get(2)}")
print("-" * 60)


# ============================================================================
# LIST COMPREHENSIONS: Efficient Data Manipulation
# ============================================================================

# Problem 2: List Comprehension Examples
print("\nLIST COMPREHENSIONS")
print("=" * 60)

# Square all even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squared_evens = [x**2 for x in numbers if x % 2 == 0]
print(f"Original: {numbers}")
print(f"Squared evens: {squared_evens}")

# Filter and transform
words = ["python", "java", "c++", "javascript", "go"]
upper_long_words = [word.upper() for word in words if len(word) > 4]
print(f"Words: {words}")
print(f"Upper long words: {upper_long_words}")

# Matrix operations
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
print(f"Matrix: {matrix}")
print(f"Flattened: {flattened}")
print("-" * 60)


# ============================================================================
# SETS: Unique Elements and Set Operations
# ============================================================================

# Problem 3: Set Operations for DSA
print("\nSET OPERATIONS")
print("=" * 60)

def find_union(set1, set2):
    """Find union of two sets."""
    return set1.union(set2)  # O(n + m)

def find_intersection(set1, set2):
    """Find intersection of two sets."""
    return set1.intersection(set2)  # O(min(n, m))

def find_difference(set1, set2):
    """Find elements in set1 but not in set2."""
    return set1.difference(set2)  # O(n)

# Test set operations
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}
print(f"Set A: {set_a}")
print(f"Set B: {set_b}")
print(f"Union: {find_union(set_a, set_b)}")
print(f"Intersection: {find_intersection(set_a, set_b)}")
print(f"A - B: {find_difference(set_a, set_b)}")
print("-" * 60)


# Problem 4: Remove Duplicates from List
def remove_duplicates_list(arr):
    """
    Remove duplicates using set.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    return list(set(arr))

# Test remove duplicates
with_duplicates = [1, 2, 2, 3, 4, 4, 5, 6, 6]
unique = remove_duplicates_list(with_duplicates)
print(f"With duplicates: {with_duplicates}")
print(f"Unique: {unique}")
print("-" * 60)


# ============================================================================
# DICTIONARIES: Hash Tables
# ============================================================================

# Problem 5: Frequency Counter
def frequency_counter(arr):
    """
    Count frequency of each element using dictionary.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    freq = {}
    for item in arr:
        freq[item] = freq.get(item, 0) + 1
    return freq

# Test frequency counter
arr = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
freq = frequency_counter(arr)
print(f"\nFREQUENCY COUNTER")
print("=" * 60)
print(f"Array: {arr}")
print(f"Frequencies: {freq}")
print("-" * 60)


# Problem 6: Two Sum Problem
def two_sum(nums, target):
    """
    Find two numbers that add up to target.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return None

# Test two sum
nums = [2, 7, 11, 15]
target = 9
result = two_sum(nums, target)
print(f"\nTWO SUM PROBLEM")
print("=" * 60)
print(f"Array: {nums}, Target: {target}")
print(f"Indices: {result}")
print("-" * 60)


# Problem 7: Group Anagrams
def group_anagrams(words):
    """
    Group words that are anagrams of each other.
    
    Time Complexity: O(n * k log k) where k is max word length
    Space Complexity: O(n * k)
    """
    anagram_groups = {}
    for word in words:
        # Sort characters to create key
        key = ''.join(sorted(word))
        if key not in anagram_groups:
            anagram_groups[key] = []
        anagram_groups[key].append(word)
    return list(anagram_groups.values())

# Test group anagrams
word_list = ["eat", "tea", "tan", "ate", "nat", "bat"]
groups = group_anagrams(word_list)
print(f"\nGROUP ANAGRAMS")
print("=" * 60)
print(f"Words: {word_list}")
print(f"Groups: {groups}")
print("-" * 60)


# ============================================================================
# STRING OPERATIONS: Important for DSA
# ============================================================================

# Problem 8: Check Palindrome
def is_palindrome(s):
    """
    Check if string is palindrome.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    s = s.lower().replace(" ", "")  # Remove spaces and convert to lowercase
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

# Test palindrome
test_strings = ["racecar", "hello", "A man a plan a canal Panama"]
print(f"\nPALINDROME CHECK")
print("=" * 60)
for s in test_strings:
    print(f"'{s}' is palindrome: {is_palindrome(s)}")
print("-" * 60)


# Problem 9: Reverse Words in String
def reverse_words(s):
    """
    Reverse order of words in a string.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    words = s.split()
    return ' '.join(reversed(words))

# Test reverse words
sentence = "Hello World from Python"
reversed_sentence = reverse_words(sentence)
print(f"\nREVERSE WORDS")
print("=" * 60)
print(f"Original: {sentence}")
print(f"Reversed: {reversed_sentence}")
print("-" * 60)


# Problem 10: Count Characters
def count_characters(s):
    """
    Count frequency of each character.
    
    Time Complexity: O(n)
    Space Complexity: O(k) where k is unique characters
    """
    char_count = {}
    for char in s:
        if char != ' ':  # Ignore spaces
            char_count[char] = char_count.get(char, 0) + 1
    return char_count

# Test count characters
text = "hello world"
char_counts = count_characters(text)
print(f"\nCHARACTER COUNT")
print("=" * 60)
print(f"Text: '{text}'")
print(f"Character frequencies: {char_counts}")
print("-" * 60)

