"""
DAY 35-37: String Algorithms
=============================

Topics Covered:
- String matching algorithms
- Pattern searching
- String manipulation
- Anagrams and palindromes
"""

# ============================================================================
# STRING PATTERN MATCHING
# ============================================================================

def naive_pattern_search(text, pattern):
    """
    Naive pattern matching: Check all positions.
    
    Time Complexity: O(n * m) where n=text length, m=pattern length
    Space Complexity: O(1)
    """
    n, m = len(text), len(pattern)
    indices = []
    
    for i in range(n - m + 1):
        if text[i:i + m] == pattern:
            indices.append(i)
    
    return indices

print("=" * 60)
print("NAIVE PATTERN SEARCH")
print("=" * 60)
text = "ABABDABACDABABCABC"
pattern = "ABABCABC"
matches = naive_pattern_search(text, pattern)
print(f"Text: {text}")
print(f"Pattern: {pattern}")
print(f"Found at indices: {matches}")
print("-" * 60)


# ============================================================================
# KMP ALGORITHM (Knuth-Morris-Pratt)
# ============================================================================

def kmp_search(text, pattern):
    """
    KMP Algorithm: Efficient pattern matching using prefix function.
    
    Time Complexity: O(n + m)
    Space Complexity: O(m)
    """
    def build_lps(pattern):
        """Build Longest Proper Prefix which is also Suffix array."""
        m = len(pattern)
        lps = [0] * m
        length = 0
        i = 1
        
        while i < m:
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        
        return lps
    
    n, m = len(text), len(pattern)
    if m == 0:
        return []
    
    lps = build_lps(pattern)
    indices = []
    i = j = 0  # i for text, j for pattern
    
    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1
        
        if j == m:
            indices.append(i - j)
            j = lps[j - 1]
        elif i < n and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    
    return indices

print("\nKMP ALGORITHM")
print("=" * 60)
text = "ABABDABACDABABCABC"
pattern = "ABABCABC"
matches = kmp_search(text, pattern)
print(f"Text: {text}")
print(f"Pattern: {pattern}")
print(f"Found at indices: {matches}")
print("-" * 60)


# ============================================================================
# RABIN-KARP ALGORITHM
# ============================================================================

def rabin_karp_search(text, pattern):
    """
    Rabin-Karp: Pattern matching using hash function.
    
    Time Complexity: O(n + m) average, O(n * m) worst case
    Space Complexity: O(1)
    """
    n, m = len(text), len(pattern)
    if m == 0 or m > n:
        return []
    
    # Prime number for hash
    prime = 101
    d = 256  # Number of characters
    
    # Calculate hash for pattern and first window
    h = 1
    for i in range(m - 1):
        h = (h * d) % prime
    
    pattern_hash = 0
    window_hash = 0
    
    for i in range(m):
        pattern_hash = (d * pattern_hash + ord(pattern[i])) % prime
        window_hash = (d * window_hash + ord(text[i])) % prime
    
    indices = []
    
    # Slide pattern over text
    for i in range(n - m + 1):
        if pattern_hash == window_hash:
            # Check if characters match
            if text[i:i + m] == pattern:
                indices.append(i)
        
        if i < n - m:
            window_hash = (d * (window_hash - ord(text[i]) * h) + ord(text[i + m])) % prime
            if window_hash < 0:
                window_hash += prime
    
    return indices

print("\nRABIN-KARP ALGORITHM")
print("=" * 60)
text = "GEEKS FOR GEEKS"
pattern = "GEEK"
matches = rabin_karp_search(text, pattern)
print(f"Text: {text}")
print(f"Pattern: {pattern}")
print(f"Found at indices: {matches}")
print("-" * 60)


# ============================================================================
# LONGEST COMMON SUBSEQUENCE (LCS)
# ============================================================================

def longest_common_subsequence(s1, s2):
    """
    Find longest common subsequence between two strings.
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Build DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    # Reconstruct LCS
    lcs = []
    i, j = m, n
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            lcs.append(s1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    
    return ''.join(reversed(lcs))

print("\nLONGEST COMMON SUBSEQUENCE")
print("=" * 60)
s1 = "ABCDGH"
s2 = "AEDFHR"
lcs = longest_common_subsequence(s1, s2)
print(f"String 1: {s1}")
print(f"String 2: {s2}")
print(f"LCS: {lcs}, Length: {len(lcs)}")
print("-" * 60)


# ============================================================================
# LONGEST PALINDROMIC SUBSEQUENCE
# ============================================================================

def longest_palindromic_subsequence(s):
    """
    Find longest palindromic subsequence.
    
    Time Complexity: O(n²)
    Space Complexity: O(n²)
    """
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    
    # Every single character is palindrome
    for i in range(n):
        dp[i][i] = 1
    
    # Fill table
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            
            if s[i] == s[j]:
                dp[i][j] = dp[i + 1][j - 1] + 2
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
    
    return dp[0][n - 1]

print("\nLONGEST PALINDROMIC SUBSEQUENCE")
print("=" * 60)
s = "BBABCBCAB"
lps_length = longest_palindromic_subsequence(s)
print(f"String: {s}")
print(f"Longest palindromic subsequence length: {lps_length}")
print("-" * 60)


# ============================================================================
# EDIT DISTANCE (Levenshtein Distance)
# ============================================================================

def edit_distance(s1, s2):
    """
    Calculate minimum edit distance (Levenshtein distance).
    
    Operations: Insert, Delete, Replace
    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Base cases
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    # Fill DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],      # Delete
                    dp[i][j - 1],      # Insert
                    dp[i - 1][j - 1]   # Replace
                )
    
    return dp[m][n]

print("\nEDIT DISTANCE")
print("=" * 60)
s1 = "kitten"
s2 = "sitting"
distance = edit_distance(s1, s2)
print(f"String 1: {s1}")
print(f"String 2: {s2}")
print(f"Edit distance: {distance}")
print("-" * 60)


# ============================================================================
# VALID ANAGRAM
# ============================================================================

def is_anagram(s1, s2):
    """
    Check if two strings are anagrams.
    
    Time Complexity: O(n)
    Space Complexity: O(1) - fixed size counter
    """
    if len(s1) != len(s2):
        return False
    
    count = [0] * 26
    
    for char in s1:
        count[ord(char.lower()) - ord('a')] += 1
    
    for char in s2:
        count[ord(char.lower()) - ord('a')] -= 1
        if count[ord(char.lower()) - ord('a')] < 0:
            return False
    
    return True

print("\nANAGRAM CHECK")
print("=" * 60)
pairs = [("listen", "silent"), ("anagram", "nagaram"), ("rat", "car")]
for s1, s2 in pairs:
    print(f"'{s1}' and '{s2}' are anagrams: {is_anagram(s1, s2)}")
print("-" * 60)


# ============================================================================
# LONGEST SUBSTRING WITHOUT REPEATING CHARACTERS
# ============================================================================

def longest_substring_no_repeat(s):
    """
    Find length of longest substring without repeating characters.
    
    Time Complexity: O(n)
    Space Complexity: O(min(n, m)) where m is charset size
    """
    char_map = {}
    max_length = 0
    start = 0
    
    for end in range(len(s)):
        if s[end] in char_map:
            start = max(start, char_map[s[end]] + 1)
        
        char_map[s[end]] = end
        max_length = max(max_length, end - start + 1)
    
    return max_length

print("\nLONGEST SUBSTRING WITHOUT REPEATING CHARACTERS")
print("=" * 60)
test_strings = ["abcabcbb", "bbbbb", "pwwkew"]
for s in test_strings:
    length = longest_substring_no_repeat(s)
    print(f"'{s}': Length = {length}")
print("-" * 60)


# ============================================================================
# Z-ALGORITHM (Pattern Matching)
# ============================================================================

def z_algorithm(text, pattern):
    """
    Z-Algorithm for pattern matching.
    
    Time Complexity: O(n + m)
    Space Complexity: O(n + m)
    """
    combined = pattern + "$" + text
    n = len(combined)
    z = [0] * n
    left = right = 0
    
    for i in range(1, n):
        if i > right:
            left = right = i
            while right < n and combined[right - left] == combined[right]:
                right += 1
            z[i] = right - left
            right -= 1
        else:
            k = i - left
            if z[k] < right - i + 1:
                z[i] = z[k]
            else:
                left = i
                while right < n and combined[right - left] == combined[right]:
                    right += 1
                z[i] = right - left
                right -= 1
    
    # Find matches
    pattern_len = len(pattern)
    matches = []
    for i in range(len(z)):
        if z[i] == pattern_len:
            matches.append(i - pattern_len - 1)
    
    return matches

print("\nZ-ALGORITHM")
print("=" * 60)
text = "ABABDABACDABABCABC"
pattern = "ABABCABC"
matches = z_algorithm(text, pattern)
print(f"Text: {text}")
print(f"Pattern: {pattern}")
print(f"Found at indices: {matches}")
print("-" * 60)

