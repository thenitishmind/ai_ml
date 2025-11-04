"""
DAY 99-100: Capstone Projects - Complex Problem Solving
========================================================

Combining all DSA concepts learned:
- Complex algorithmic problems
- Multiple data structures
- Advanced techniques
- Real-world applications
"""

# ============================================================================
# PROJECT 1: DESIGN LRU CACHE (Complete Implementation)
# ============================================================================

class LRUNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    """
    Complete LRU Cache implementation.
    Combines: Hash Table + Doubly Linked List
    """
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.head = LRUNode(0, 0)
        self.tail = LRUNode(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def _add_node(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
    
    def _remove_node(self, node):
        prev = node.prev
        next_node = node.next
        prev.next = next_node
        next_node.prev = prev
    
    def _move_to_head(self, node):
        self._remove_node(node)
        self._add_node(node)
    
    def get(self, key):
        if key in self.cache:
            node = self.cache[key]
            self._move_to_head(node)
            return node.value
        return -1
    
    def put(self, key, value):
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self._move_to_head(node)
        else:
            if len(self.cache) >= self.capacity:
                tail = self.tail.prev
                self._remove_node(tail)
                del self.cache[tail.key]
            
            new_node = LRUNode(key, value)
            self.cache[key] = new_node
            self._add_node(new_node)

print("=" * 60)
print("PROJECT 1: LRU CACHE")
print("=" * 60)
cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
print(f"Get 1: {cache.get(1)}")
cache.put(3, 3)
print(f"Get 2: {cache.get(2)}")
print(f"Get 3: {cache.get(3)}")
print("-" * 60)


# ============================================================================
# PROJECT 2: MERGE K SORTED LISTS
# ============================================================================

import heapq

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def merge_k_lists(lists):
    """
    Merge k sorted linked lists.
    Uses: Heap (Priority Queue)
    
    Time Complexity: O(n log k)
    """
    heap = []
    
    # Add first node of each list to heap
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    
    dummy = ListNode()
    current = dummy
    
    while heap:
        val, idx, node = heapq.heappop(heap)
        current.next = node
        current = current.next
        
        if node.next:
            heapq.heappush(heap, (node.next.val, idx, node.next))
    
    return dummy.next

print("\nPROJECT 2: MERGE K SORTED LISTS")
print("=" * 60)
# Create sample lists (simplified for demo)
print("Merging k sorted lists using heap")
print("-" * 60)


# ============================================================================
# PROJECT 3: DESIGN TWITTER (Social Media Feed)
# ============================================================================

from collections import defaultdict, deque

class Twitter:
    """
    Design Twitter-like system.
    Uses: Hash Tables, Heaps, Graphs (Follow relationships)
    """
    def __init__(self):
        self.tweets = defaultdict(deque)
        self.follows = defaultdict(set)
        self.time = 0
    
    def post_tweet(self, userId, tweetId):
        """Post a tweet."""
        self.tweets[userId].appendleft((self.time, tweetId))
        if len(self.tweets[userId]) > 10:
            self.tweets[userId].pop()
        self.time += 1
    
    def get_news_feed(self, userId):
        """Get 10 most recent tweets from user and followees."""
        heap = []
        self.follows[userId].add(userId)  # Include own tweets
        
        for followeeId in self.follows[userId]:
            if followeeId in self.tweets:
                for time, tweetId in self.tweets[followeeId]:
                    heapq.heappush(heap, (-time, tweetId))
                    if len(heap) > 10:
                        heapq.heappop(heap)
        
        result = []
        while heap:
            result.append(heapq.heappop(heap)[1])
        return result[::-1]
    
    def follow(self, followerId, followeeId):
        """Follow a user."""
        self.follows[followerId].add(followeeId)
    
    def unfollow(self, followerId, followeeId):
        """Unfollow a user."""
        self.follows[followerId].discard(followeeId)

print("\nPROJECT 3: DESIGN TWITTER")
print("=" * 60)
twitter = Twitter()
twitter.post_tweet(1, 5)
twitter.follow(1, 2)
twitter.post_tweet(2, 6)
print(f"Feed for user 1: {twitter.get_news_feed(1)}")
print("-" * 60)


# ============================================================================
# PROJECT 4: WORD SEARCH II (Trie + Backtracking)
# ============================================================================

class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

class WordSearch:
    """
    Find all words in 2D grid.
    Combines: Trie + DFS/Backtracking
    """
    def __init__(self, board, words):
        self.board = board
        self.words = words
        self.result = set()
        self.trie = self._build_trie(words)
    
    def _build_trie(self, words):
        root = TrieNode()
        for word in words:
            node = root
            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()
                node = node.children[char]
            node.word = word
        return root
    
    def find_words(self):
        """Find all words in board."""
        for i in range(len(self.board)):
            for j in range(len(self.board[0])):
                self._dfs(i, j, self.trie)
        return list(self.result)
    
    def _dfs(self, i, j, node):
        char = self.board[i][j]
        if char not in node.children:
            return
        
        node = node.children[char]
        if node.word:
            self.result.add(node.word)
        
        self.board[i][j] = '#'  # Mark as visited
        
        for di, dj in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            ni, nj = i + di, j + dj
            if 0 <= ni < len(self.board) and 0 <= nj < len(self.board[0]):
                self._dfs(ni, nj, node)
        
        self.board[i][j] = char  # Backtrack

print("\nPROJECT 4: WORD SEARCH II")
print("=" * 60)
board = [['o','a','a','n'],['e','t','a','e'],['i','h','k','r'],['i','f','l','v']]
words = ["oath","pea","eat","rain"]
ws = WordSearch([row[:] for row in board], words)
found = ws.find_words()
print(f"Board: {board}")
print(f"Words to find: {words}")
print(f"Words found: {found}")
print("-" * 60)


# ============================================================================
# PROJECT 5: DESIGN CALENDAR (Interval Management)
# ============================================================================

class MyCalendar:
    """
    Calendar booking system.
    Uses: Binary Search Tree concept, Intervals
    """
    def __init__(self):
        self.bookings = []
    
    def book(self, start, end):
        """Book a time slot if available."""
        for s, e in self.bookings:
            if start < e and end > s:
                return False
        
        self.bookings.append((start, end))
        return True

print("\nPROJECT 5: DESIGN CALENDAR")
print("=" * 60)
calendar = MyCalendar()
print(f"Book [10, 20]: {calendar.book(10, 20)}")
print(f"Book [15, 25]: {calendar.book(15, 25)}")
print(f"Book [20, 30]: {calendar.book(20, 30)}")
print("-" * 60)

print("\n" + "=" * 60)
print("CONGRATULATIONS!")
print("You have completed the 100-Day DSA Program!")
print("=" * 60)
print("""
Summary of Concepts Covered:
- Arrays, Lists, Stacks, Queues
- Hash Tables, Trees, Graphs
- Sorting and Searching Algorithms
- Dynamic Programming
- Greedy Algorithms
- Backtracking
- Advanced Data Structures
- Complex Problem Solving
""")
print("=" * 60)

