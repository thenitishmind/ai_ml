"""
DAY 46-48: Graph Algorithms
============================

Topics Covered:
- Graph representation (Adjacency List, Matrix)
- BFS (Breadth First Search)
- DFS (Depth First Search)
- Shortest Path Algorithms
"""

from collections import defaultdict, deque

# ============================================================================
# GRAPH REPRESENTATION
# ============================================================================

class Graph:
    """Graph using adjacency list."""
    def __init__(self):
        self.graph = defaultdict(list)
    
    def add_edge(self, u, v, directed=False):
        """Add edge between u and v."""
        self.graph[u].append(v)
        if not directed:
            self.graph[v].append(u)
    
    def display(self):
        """Display graph."""
        for node in self.graph:
            print(f"{node}: {self.graph[node]}")

print("=" * 60)
print("GRAPH REPRESENTATION")
print("=" * 60)
g = Graph()
g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 2)
g.add_edge(2, 3)
g.add_edge(3, 3)
print("Graph adjacency list:")
g.display()
print("-" * 60)


# ============================================================================
# BFS (Breadth First Search)
# ============================================================================

def bfs(graph, start):
    """
    BFS traversal of graph.
    
    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    visited = set()
    queue = deque([start])
    visited.add(start)
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph.graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return result

def bfs_shortest_path(graph, start, end):
    """Find shortest path using BFS."""
    if start == end:
        return [start]
    
    visited = set()
    queue = deque([(start, [start])])
    visited.add(start)
    
    while queue:
        node, path = queue.popleft()
        
        for neighbor in graph.graph[node]:
            if neighbor == end:
                return path + [neighbor]
            
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    
    return None

print("\nBFS TRAVERSAL")
print("=" * 60)
print(f"BFS from 0: {bfs(g, 0)}")
print(f"Shortest path from 0 to 3: {bfs_shortest_path(g, 0, 3)}")
print("-" * 60)


# ============================================================================
# DFS (Depth First Search)
# ============================================================================

def dfs_recursive(graph, start, visited=None, result=None):
    """
    DFS using recursion.
    
    Time Complexity: O(V + E)
    Space Complexity: O(V) - recursion stack
    """
    if visited is None:
        visited = set()
    if result is None:
        result = []
    
    visited.add(start)
    result.append(start)
    
    for neighbor in graph.graph[start]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited, result)
    
    return result

def dfs_iterative(graph, start):
    """
    DFS using stack (iterative).
    
    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    visited = set()
    stack = [start]
    result = []
    
    while stack:
        node = stack.pop()
        
        if node not in visited:
            visited.add(node)
            result.append(node)
            
            for neighbor in graph.graph[node]:
                if neighbor not in visited:
                    stack.append(neighbor)
    
    return result

print("\nDFS TRAVERSAL")
print("=" * 60)
print(f"DFS recursive from 0: {dfs_recursive(g, 0)}")
print(f"DFS iterative from 0: {dfs_iterative(g, 0)}")
print("-" * 60)


# ============================================================================
# CYCLE DETECTION
# ============================================================================

def has_cycle_undirected(graph):
    """Detect cycle in undirected graph."""
    visited = set()
    
    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph.graph[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False
    
    for node in graph.graph:
        if node not in visited:
            if dfs(node, -1):
                return True
    return False

def has_cycle_directed(graph):
    """Detect cycle in directed graph."""
    WHITE, GRAY, BLACK = 0, 1, 2
    color = defaultdict(lambda: WHITE)
    
    def dfs(node):
        color[node] = GRAY
        for neighbor in graph.graph[node]:
            if color[neighbor] == GRAY:
                return True
            if color[neighbor] == WHITE and dfs(neighbor):
                return True
        color[node] = BLACK
        return False
    
    for node in graph.graph:
        if color[node] == WHITE:
            if dfs(node):
                return True
    return False

print("\nCYCLE DETECTION")
print("=" * 60)
print(f"Has cycle (undirected): {has_cycle_undirected(g)}")
g_directed = Graph()
g_directed.add_edge(0, 1, directed=True)
g_directed.add_edge(1, 2, directed=True)
g_directed.add_edge(2, 0, directed=True)
print(f"Has cycle (directed): {has_cycle_directed(g_directed)}")
print("-" * 60)


# ============================================================================
# TOPOLOGICAL SORT
# ============================================================================

def topological_sort(graph):
    """
    Topological sort for DAG (Directed Acyclic Graph).
    
    Time Complexity: O(V + E)
    """
    in_degree = defaultdict(int)
    
    # Calculate in-degrees
    for node in graph.graph:
        for neighbor in graph.graph[node]:
            in_degree[neighbor] += 1
    
    # Find nodes with no incoming edges
    queue = deque([node for node in graph.graph if in_degree[node] == 0])
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph.graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    return result if len(result) == len(graph.graph) else None

print("\nTOPOLOGICAL SORT")
print("=" * 60)
dag = Graph()
dag.add_edge(5, 2, directed=True)
dag.add_edge(5, 0, directed=True)
dag.add_edge(4, 0, directed=True)
dag.add_edge(4, 1, directed=True)
dag.add_edge(2, 3, directed=True)
dag.add_edge(3, 1, directed=True)
topo_order = topological_sort(dag)
print(f"Topological order: {topo_order}")
print("-" * 60)

