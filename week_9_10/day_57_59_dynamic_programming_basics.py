"""
DAY 57-59: Dynamic Programming Basics
======================================

Topics Covered:
- Memoization vs Tabulation
- Fibonacci (DP approach)
- Longest Common Subsequence
- Knapsack Problem
- Coin Change
"""

# ============================================================================
# FIBONACCI WITH DP
# ============================================================================

def fibonacci_memoization(n, memo={}):
    """
    Fibonacci using memoization (top-down DP).
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    
    memo[n] = fibonacci_memoization(n - 1, memo) + fibonacci_memoization(n - 2, memo)
    return memo[n]

def fibonacci_tabulation(n):
    """
    Fibonacci using tabulation (bottom-up DP).
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if n <= 1:
        return n
    
    dp = [0] * (n + 1)
    dp[1] = 1
    
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    
    return dp[n]

def fibonacci_optimized(n):
    """
    Fibonacci with O(1) space.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if n <= 1:
        return n
    
    prev2, prev1 = 0, 1
    for i in range(2, n + 1):
        curr = prev1 + prev2
        prev2 = prev1
        prev1 = curr
    
    return prev1

print("=" * 60)
print("FIBONACCI WITH DP")
print("=" * 60)
n = 10
print(f"Fibonacci({n}):")
print(f"Memoization: {fibonacci_memoization(n)}")
print(f"Tabulation: {fibonacci_tabulation(n)}")
print(f"Optimized: {fibonacci_optimized(n)}")
print("-" * 60)


# ============================================================================
# LONGEST COMMON SUBSEQUENCE (LCS)
# ============================================================================

def lcs_memo(s1, s2, i, j, memo):
    """LCS using memoization."""
    if (i, j) in memo:
        return memo[(i, j)]
    
    if i == 0 or j == 0:
        return 0
    
    if s1[i - 1] == s2[j - 1]:
        memo[(i, j)] = 1 + lcs_memo(s1, s2, i - 1, j - 1, memo)
    else:
        memo[(i, j)] = max(
            lcs_memo(s1, s2, i - 1, j, memo),
            lcs_memo(s1, s2, i, j - 1, memo)
        )
    
    return memo[(i, j)]

def lcs_tabulation(s1, s2):
    """
    LCS using tabulation.
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    return dp[m][n]

print("\nLONGEST COMMON SUBSEQUENCE")
print("=" * 60)
s1, s2 = "ABCDGH", "AEDFHR"
print(f"String 1: {s1}")
print(f"String 2: {s2}")
print(f"LCS length (memo): {lcs_memo(s1, s2, len(s1), len(s2), {})}")
print(f"LCS length (tab): {lcs_tabulation(s1, s2)}")
print("-" * 60)


# ============================================================================
# KNAPSACK PROBLEM
# ============================================================================

def knapsack_recursive(weights, values, capacity, n):
    """
    0/1 Knapsack using recursion.
    
    Time Complexity: O(2^n)
    """
    if n == 0 or capacity == 0:
        return 0
    
    if weights[n - 1] > capacity:
        return knapsack_recursive(weights, values, capacity, n - 1)
    
    return max(
        values[n - 1] + knapsack_recursive(weights, values, capacity - weights[n - 1], n - 1),
        knapsack_recursive(weights, values, capacity, n - 1)
    )

def knapsack_dp(weights, values, capacity):
    """
    0/1 Knapsack using DP.
    
    Time Complexity: O(n * capacity)
    Space Complexity: O(n * capacity)
    """
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    values[i - 1] + dp[i - 1][w - weights[i - 1]],
                    dp[i - 1][w]
                )
            else:
                dp[i][w] = dp[i - 1][w]
    
    return dp[n][capacity]

print("\n0/1 KNAPSACK PROBLEM")
print("=" * 60)
weights = [10, 20, 30]
values = [60, 100, 120]
capacity = 50
print(f"Weights: {weights}")
print(f"Values: {values}")
print(f"Capacity: {capacity}")
print(f"Max value (DP): {knapsack_dp(weights, values, capacity)}")
print("-" * 60)


# ============================================================================
# COIN CHANGE PROBLEM
# ============================================================================

def coin_change_min_coins(coins, amount):
    """
    Minimum coins needed to make amount.
    
    Time Complexity: O(amount * n)
    Space Complexity: O(amount)
    """
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = min(dp[i], dp[i - coin] + 1)
    
    return dp[amount] if dp[amount] != float('inf') else -1

def coin_change_ways(coins, amount):
    """
    Number of ways to make amount.
    
    Time Complexity: O(amount * n)
    Space Complexity: O(amount)
    """
    dp = [0] * (amount + 1)
    dp[0] = 1
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] += dp[i - coin]
    
    return dp[amount]

print("\nCOIN CHANGE PROBLEM")
print("=" * 60)
coins = [1, 3, 4]
amount = 6
print(f"Coins: {coins}")
print(f"Amount: {amount}")
print(f"Min coins needed: {coin_change_min_coins(coins, amount)}")
print(f"Number of ways: {coin_change_ways(coins, amount)}")
print("-" * 60)

