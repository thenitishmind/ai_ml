"""
DAY 43-45: Advanced Trees
=========================

Topics Covered:
- AVL Tree (Self-balancing BST)
- Red-Black Tree concepts
- Heap (Min/Max Heap)
- Trie (Prefix Tree)
- Segment Tree
"""

# ============================================================================
# AVL TREE (Self-balancing Binary Search Tree)
# ============================================================================

class AVLNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:
    """
    AVL Tree: Self-balancing BST where height difference <= 1.
    
    Time Complexity: O(log n) for all operations
    """
    def get_height(self, node):
        if not node:
            return 0
        return node.height
    
    def get_balance(self, node):
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)
    
    def rotate_right(self, y):
        """Right rotation."""
        x = y.left
        T2 = x.right
        
        x.right = y
        y.left = T2
        
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        
        return x
    
    def rotate_left(self, x):
        """Left rotation."""
        y = x.right
        T2 = y.left
        
        y.left = x
        x.right = T2
        
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        
        return y
    
    def insert(self, root, value):
        """Insert and balance."""
        if not root:
            return AVLNode(value)
        
        if value < root.value:
            root.left = self.insert(root.left, value)
        elif value > root.value:
            root.right = self.insert(root.right, value)
        else:
            return root
        
        root.height = 1 + max(self.get_height(root.left), self.get_height(root.right))
        balance = self.get_balance(root)
        
        # Left Left Case
        if balance > 1 and value < root.left.value:
            return self.rotate_right(root)
        
        # Right Right Case
        if balance < -1 and value > root.right.value:
            return self.rotate_left(root)
        
        # Left Right Case
        if balance > 1 and value > root.left.value:
            root.left = self.rotate_left(root.left)
            return self.rotate_right(root)
        
        # Right Left Case
        if balance < -1 and value < root.right.value:
            root.right = self.rotate_right(root.right)
            return self.rotate_left(root)
        
        return root
    
    def inorder(self, root):
        """Inorder traversal."""
        if not root:
            return []
        return self.inorder(root.left) + [root.value] + self.inorder(root.right)

print("=" * 60)
print("AVL TREE")
print("=" * 60)
avl = AVLTree()
root = None
values = [10, 20, 30, 40, 50, 25]
for val in values:
    root = avl.insert(root, val)
print(f"Inserted: {values}")
print(f"Inorder: {avl.inorder(root)}")
print("-" * 60)


# ============================================================================
# HEAP (Min/Max Heap)
# ============================================================================

import heapq

class MinHeap:
    """Min Heap implementation."""
    def __init__(self):
        self.heap = []
    
    def parent(self, i):
        return (i - 1) // 2
    
    def insert(self, value):
        """Insert element."""
        self.heap.append(value)
        self._heapify_up(len(self.heap) - 1)
    
    def _heapify_up(self, i):
        """Bubble up to maintain heap property."""
        while i > 0 and self.heap[self.parent(i)] > self.heap[i]:
            self.heap[i], self.heap[self.parent(i)] = self.heap[self.parent(i)], self.heap[i]
            i = self.parent(i)
    
    def extract_min(self):
        """Extract minimum element."""
        if not self.heap:
            return None
        
        if len(self.heap) == 1:
            return self.heap.pop()
        
        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._heapify_down(0)
        
        return root
    
    def _heapify_down(self, i):
        """Bubble down to maintain heap property."""
        smallest = i
        left = 2 * i + 1
        right = 2 * i + 2
        
        if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
            smallest = left
        
        if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
            smallest = right
        
        if smallest != i:
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            self._heapify_down(smallest)

print("\nMIN HEAP")
print("=" * 60)
heap = MinHeap()
values = [3, 2, 1, 5, 6, 4]
for val in values:
    heap.insert(val)
print(f"Inserted: {values}")
print("Extracting min:")
while heap.heap:
    print(heap.extract_min(), end=" ")
print()
print("-" * 60)


# ============================================================================
# TRIE (Prefix Tree)
# ============================================================================

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Trie:
    """
    Trie data structure for efficient string operations.
    
    Time Complexity:
    - Insert: O(m) where m is word length
    - Search: O(m)
    - Prefix Search: O(m)
    """
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        """Insert word into trie."""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True
    
    def search(self, word):
        """Search if word exists."""
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word
    
    def starts_with(self, prefix):
        """Check if any word starts with prefix."""
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True
    
    def get_all_words_with_prefix(self, prefix):
        """Get all words with given prefix."""
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]
        
        words = []
        self._collect_words(node, prefix, words)
        return words
    
    def _collect_words(self, node, prefix, words):
        """Collect all words from node."""
        if node.is_end_of_word:
            words.append(prefix)
        for char, child in node.children.items():
            self._collect_words(child, prefix + char, words)

print("\nTRIE")
print("=" * 60)
trie = Trie()
words = ["apple", "app", "application", "apply", "banana", "band"]
for word in words:
    trie.insert(word)

print(f"Inserted words: {words}")
print(f"Search 'app': {trie.search('app')}")
print(f"Search 'appl': {trie.search('appl')}")
print(f"Starts with 'app': {trie.starts_with('app')}")
print(f"All words with prefix 'app': {trie.get_all_words_with_prefix('app')}")
print("-" * 60)


# ============================================================================
# SEGMENT TREE
# ============================================================================

class SegmentTree:
    """
    Segment Tree for range queries.
    
    Time Complexity:
    - Build: O(n)
    - Query: O(log n)
    - Update: O(log n)
    """
    def __init__(self, arr):
        self.n = len(arr)
        self.size = 2 ** (self.n.bit_length())
        self.tree = [0] * (2 * self.size)
        self._build(arr)
    
    def _build(self, arr):
        """Build segment tree."""
        for i in range(self.n):
            self.tree[self.size + i] = arr[i]
        for i in range(self.size - 1, 0, -1):
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]
    
    def query(self, l, r):
        """Query range sum [l, r)."""
        l += self.size
        r += self.size
        result = 0
        
        while l < r:
            if l % 2 == 1:
                result += self.tree[l]
                l += 1
            if r % 2 == 1:
                r -= 1
                result += self.tree[r]
            l //= 2
            r //= 2
        
        return result
    
    def update(self, index, value):
        """Update value at index."""
        index += self.size
        self.tree[index] = value
        index //= 2
        
        while index:
            self.tree[index] = self.tree[2 * index] + self.tree[2 * index + 1]
            index //= 2

print("\nSEGMENT TREE")
print("=" * 60)
arr = [1, 3, 5, 7, 9, 11]
seg_tree = SegmentTree(arr)
print(f"Array: {arr}")
print(f"Sum [1, 4): {seg_tree.query(1, 4)}")
print(f"Sum [0, 6): {seg_tree.query(0, 6)}")
seg_tree.update(2, 10)
print(f"After updating index 2 to 10, Sum [1, 4): {seg_tree.query(1, 4)}")
print("-" * 60)

