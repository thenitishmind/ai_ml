"""
DAY 71-73: Greedy Algorithms
============================

Topics Covered:
- Activity Selection Problem
- Fractional Knapsack
- Minimum Spanning Tree (Kruskal's)
- Huffman Coding
- Interval Scheduling
"""

# ============================================================================
# ACTIVITY SELECTION PROBLEM
# ============================================================================

def activity_selection(start, finish):
    """
    Select maximum number of non-overlapping activities.
    
    Time Complexity: O(n log n) due to sorting
    """
    activities = list(zip(start, finish))
    activities.sort(key=lambda x: x[1])  # Sort by finish time
    
    selected = []
    last_finish = -1
    
    for start_time, finish_time in activities:
        if start_time >= last_finish:
            selected.append((start_time, finish_time))
            last_finish = finish_time
    
    return selected

print("=" * 60)
print("ACTIVITY SELECTION PROBLEM")
print("=" * 60)
start = [1, 3, 0, 5, 8, 5]
finish = [2, 4, 6, 7, 9, 9]
selected = activity_selection(start, finish)
print(f"Start times: {start}")
print(f"Finish times: {finish}")
print(f"Selected activities: {selected}")
print(f"Maximum activities: {len(selected)}")
print("-" * 60)


# ============================================================================
# FRACTIONAL KNAPSACK
# ============================================================================

def fractional_knapsack(weights, values, capacity):
    """
    Fractional knapsack: Can take fractions of items.
    
    Time Complexity: O(n log n)
    """
    items = list(zip(weights, values))
    items.sort(key=lambda x: x[1] / x[0], reverse=True)  # Sort by value/weight
    
    total_value = 0
    remaining_capacity = capacity
    
    for weight, value in items:
        if remaining_capacity >= weight:
            total_value += value
            remaining_capacity -= weight
        else:
            fraction = remaining_capacity / weight
            total_value += value * fraction
            break
    
    return total_value

print("\nFRACTIONAL KNAPSACK")
print("=" * 60)
weights = [10, 20, 30]
values = [60, 100, 120]
capacity = 50
print(f"Weights: {weights}")
print(f"Values: {values}")
print(f"Capacity: {capacity}")
print(f"Maximum value: {fractional_knapsack(weights, values, capacity)}")
print("-" * 60)


# ============================================================================
# MINIMUM SPANNING TREE - KRUSKAL'S ALGORITHM
# ============================================================================

class UnionFind:
    """Union-Find data structure for Kruskal's."""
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

def kruskal_mst(edges, n):
    """
    Kruskal's algorithm for MST.
    
    Time Complexity: O(E log E)
    """
    edges.sort(key=lambda x: x[2])  # Sort by weight
    uf = UnionFind(n)
    mst = []
    total_weight = 0
    
    for u, v, weight in edges:
        if uf.union(u, v):
            mst.append((u, v, weight))
            total_weight += weight
            if len(mst) == n - 1:
                break
    
    return mst, total_weight

print("\nKRUSKAL'S MST")
print("=" * 60)
edges = [(0, 1, 10), (0, 2, 6), (0, 3, 5), (1, 3, 15), (2, 3, 4)]
n = 4
mst, weight = kruskal_mst(edges, n)
print(f"Edges: {edges}")
print(f"MST edges: {mst}")
print(f"Total weight: {weight}")
print("-" * 60)

