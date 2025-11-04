"""
DAY 85-98: Advanced Topics
===========================

Topics Covered:
- Advanced Graph Algorithms (Dijkstra, Floyd-Warshall)
- Advanced DP Problems
- Bit Manipulation
- Advanced String Algorithms
- Fenwick Tree (Binary Indexed Tree)
"""

import heapq
from collections import defaultdict

# ============================================================================
# DIJKSTRA'S SHORTEST PATH
# ============================================================================

def dijkstra(graph, start):
    """
    Find shortest paths from start to all nodes.
    
    Time Complexity: O((V + E) log V) with binary heap
    """
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    pq = [(0, start)]
    visited = set()
    
    while pq:
        dist, node = heapq.heappop(pq)
        
        if node in visited:
            continue
        
        visited.add(node)
        
        for neighbor, weight in graph.get(node, []):
            new_dist = dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))
    
    return distances

print("=" * 60)
print("DIJKSTRA'S ALGORITHM")
print("=" * 60)
graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: []
}
distances = dijkstra(graph, 0)
print(f"Graph: {graph}")
print(f"Shortest distances from 0: {distances}")
print("-" * 60)


# ============================================================================
# FLOYD-WARSHALL (ALL PAIRS SHORTEST PATH)
# ============================================================================

def floyd_warshall(graph, n):
    """
    Find shortest paths between all pairs.
    
    Time Complexity: O(V³)
    Space Complexity: O(V²)
    """
    dist = [[float('inf')] * n for _ in range(n)]
    
    # Initialize
    for i in range(n):
        dist[i][i] = 0
    for u in graph:
        for v, w in graph[u]:
            dist[u][v] = w
    
    # Floyd-Warshall
    for k in range(n):
        for i in range(n):
            for j in range(n):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    
    return dist

print("\nFLOYD-WARSHALL")
print("=" * 60)
graph_fw = {
    0: [(1, 3), (2, 7)],
    1: [(2, 2), (3, 1)],
    2: [(3, 5)],
    3: []
}
n = 4
dist_matrix = floyd_warshall(graph_fw, n)
print("All pairs shortest distances:")
for row in dist_matrix:
    print(row)
print("-" * 60)


# ============================================================================
# BIT MANIPULATION
# ============================================================================

def count_set_bits(n):
    """Count number of set bits (Hamming weight)."""
    count = 0
    while n:
        count += n & 1
        n >>= 1
    return count

def is_power_of_two(n):
    """Check if n is power of 2."""
    return n > 0 and (n & (n - 1)) == 0

def get_bit(n, i):
    """Get i-th bit."""
    return (n >> i) & 1

def set_bit(n, i):
    """Set i-th bit."""
    return n | (1 << i)

def clear_bit(n, i):
    """Clear i-th bit."""
    return n & ~(1 << i)

def toggle_bit(n, i):
    """Toggle i-th bit."""
    return n ^ (1 << i)

print("\nBIT MANIPULATION")
print("=" * 60)
num = 13  # 1101 in binary
print(f"Number: {num} (binary: {bin(num)})")
print(f"Set bits: {count_set_bits(num)}")
print(f"Is power of 2: {is_power_of_two(16)}")
print(f"Bit at position 2: {get_bit(num, 2)}")
print(f"After setting bit 1: {set_bit(num, 1)} ({bin(set_bit(num, 1))})")
print("-" * 60)


# ============================================================================
# FENWICK TREE (BINARY INDEXED TREE)
# ============================================================================

class FenwickTree:
    """
    Fenwick Tree for prefix sums.
    
    Time Complexity:
    - Update: O(log n)
    - Query: O(log n)
    """
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)
    
    def update(self, index, delta):
        """Update value at index."""
        index += 1
        while index <= self.n:
            self.tree[index] += delta
            index += index & -index
    
    def query(self, index):
        """Query prefix sum [0, index]."""
        index += 1
        result = 0
        while index > 0:
            result += self.tree[index]
            index -= index & -index
        return result
    
    def range_query(self, left, right):
        """Query range sum [left, right]."""
        return self.query(right) - self.query(left - 1)

print("\nFENWICK TREE")
print("=" * 60)
arr = [1, 3, 5, 7, 9, 11]
ft = FenwickTree(len(arr))
for i, val in enumerate(arr):
    ft.update(i, val)

print(f"Array: {arr}")
print(f"Prefix sum [0, 3]: {ft.query(3)}")
print(f"Range sum [2, 4]: {ft.range_query(2, 4)}")
print("-" * 60)


# ============================================================================
# ADVANCED DP: LONGEST INCREASING SUBSEQUENCE
# ============================================================================

def longest_increasing_subsequence(nums):
    """
    Find length of longest increasing subsequence.
    
    Time Complexity: O(n log n)
    """
    tails = []
    for num in nums:
        left, right = 0, len(tails)
        while left < right:
            mid = (left + right) // 2
            if tails[mid] < num:
                left = mid + 1
            else:
                right = mid
        
        if left == len(tails):
            tails.append(num)
        else:
            tails[left] = num
    
    return len(tails)

print("\nLONGEST INCREASING SUBSEQUENCE")
print("=" * 60)
nums = [10, 9, 2, 5, 3, 7, 101, 18]
lis_length = longest_increasing_subsequence(nums)
print(f"Array: {nums}")
print(f"LIS length: {lis_length}")
print("-" * 60)


# ============================================================================
# SLIDING WINDOW MAXIMUM
# ============================================================================

def sliding_window_maximum(nums, k):
    """
    Find maximum in each sliding window of size k.
    
    Time Complexity: O(n)
    """
    from collections import deque
    
    dq = deque()
    result = []
    
    for i in range(len(nums)):
        # Remove indices outside window
        while dq and dq[0] <= i - k:
            dq.popleft()
        
        # Remove smaller elements
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()
        
        dq.append(i)
        
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result

print("\nSLIDING WINDOW MAXIMUM")
print("=" * 60)
nums = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3
maxes = sliding_window_maximum(nums, k)
print(f"Array: {nums}, Window size: {k}")
print(f"Maximums: {maxes}")
print("-" * 60)


# ============================================================================
# UNION-FIND WITH PATH COMPRESSION
# ============================================================================

class UnionFind:
    """Union-Find with path compression and union by rank."""
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        
        if root_x == root_y:
            return False
        
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        
        return True

print("\nUNION-FIND")
print("=" * 60)
uf = UnionFind(5)
uf.union(0, 1)
uf.union(2, 3)
uf.union(1, 2)
print(f"Find(0) == Find(3): {uf.find(0) == uf.find(3)}")
print("-" * 60)

print("\n" + "=" * 60)
print("Advanced Topics Complete!")
print("=" * 60)

