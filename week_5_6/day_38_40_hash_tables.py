"""
DAY 38-40: Hash Tables and Hash Functions
==========================================

Topics Covered:
- Hash table implementation
- Hash functions
- Collision resolution (chaining, open addressing)
- Hash table operations
"""

# ============================================================================
# HASH TABLE WITH CHAINING
# ============================================================================

class HashTableChaining:
    """
    Hash Table implementation using chaining for collision resolution.
    
    Time Complexity:
    - Insert: O(1) average, O(n) worst case
    - Search: O(1) average, O(n) worst case
    - Delete: O(1) average, O(n) worst case
    """
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.table = [[] for _ in range(capacity)]
        self.size = 0
    
    def _hash(self, key):
        """Simple hash function."""
        if isinstance(key, str):
            return sum(ord(c) for c in key) % self.capacity
        return key % self.capacity
    
    def insert(self, key, value):
        """Insert key-value pair."""
        index = self._hash(key)
        bucket = self.table[index]
        
        # Check if key already exists
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        
        bucket.append((key, value))
        self.size += 1
    
    def get(self, key):
        """Get value by key."""
        index = self._hash(key)
        bucket = self.table[index]
        
        for k, v in bucket:
            if k == key:
                return v
        
        return None
    
    def delete(self, key):
        """Delete key-value pair."""
        index = self._hash(key)
        bucket = self.table[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.size -= 1
                return True
        
        return False
    
    def __str__(self):
        result = []
        for i, bucket in enumerate(self.table):
            if bucket:
                result.append(f"Bucket {i}: {bucket}")
        return '\n'.join(result)

print("=" * 60)
print("HASH TABLE WITH CHAINING")
print("=" * 60)
ht = HashTableChaining(capacity=5)
ht.insert("apple", 10)
ht.insert("banana", 20)
ht.insert("cherry", 30)
ht.insert("date", 40)
print(ht)
print(f"\nGet 'banana': {ht.get('banana')}")
print(f"Get 'grape': {ht.get('grape')}")
ht.delete("banana")
print(f"\nAfter deleting 'banana':")
print(ht)
print("-" * 60)


# ============================================================================
# HASH TABLE WITH LINEAR PROBING
# ============================================================================

class HashTableLinearProbing:
    """
    Hash Table with linear probing for collision resolution.
    
    Time Complexity: Similar to chaining
    """
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.table = [None] * capacity
        self.size = 0
    
    def _hash(self, key):
        """Hash function."""
        if isinstance(key, str):
            return sum(ord(c) for c in key) % self.capacity
        return key % self.capacity
    
    def insert(self, key, value):
        """Insert using linear probing."""
        if self.size >= self.capacity:
            raise OverflowError("Hash table is full")
        
        index = self._hash(key)
        
        # Find next available slot
        while self.table[index] is not None and self.table[index][0] != key:
            index = (index + 1) % self.capacity
        
        if self.table[index] is None:
            self.size += 1
        
        self.table[index] = (key, value)
    
    def get(self, key):
        """Get value by key."""
        index = self._hash(key)
        start_index = index
        
        while self.table[index] is not None:
            if self.table[index][0] == key:
                return self.table[index][1]
            
            index = (index + 1) % self.capacity
            if index == start_index:
                break
        
        return None
    
    def delete(self, key):
        """Delete using rehashing."""
        index = self._hash(key)
        start_index = index
        
        while self.table[index] is not None:
            if self.table[index][0] == key:
                self.table[index] = None
                self.size -= 1
                self._rehash()
                return True
            
            index = (index + 1) % self.capacity
            if index == start_index:
                break
        
        return False
    
    def _rehash(self):
        """Rehash after deletion."""
        old_table = self.table
        self.table = [None] * self.capacity
        self.size = 0
        
        for item in old_table:
            if item is not None:
                self.insert(item[0], item[1])

print("\nHASH TABLE WITH LINEAR PROBING")
print("=" * 60)
ht_lp = HashTableLinearProbing(capacity=10)
ht_lp.insert(1, "one")
ht_lp.insert(11, "eleven")  # Collision with 1
ht_lp.insert(2, "two")
print(f"Get key 1: {ht_lp.get(1)}")
print(f"Get key 11: {ht_lp.get(11)}")
print(f"Get key 2: {ht_lp.get(2)}")
ht_lp.delete(1)
print(f"After deleting key 1, get key 11: {ht_lp.get(11)}")
print("-" * 60)


# ============================================================================
# CUCKOO HASHING
# ============================================================================

class CuckooHashTable:
    """
    Cuckoo Hashing: Uses two hash functions.
    
    Time Complexity: O(1) average for lookup
    """
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.table1 = [None] * capacity
        self.table2 = [None] * capacity
        self.max_iterations = capacity
    
    def _hash1(self, key):
        """First hash function."""
        if isinstance(key, str):
            return sum(ord(c) for c in key) % self.capacity
        return key % self.capacity
    
    def _hash2(self, key):
        """Second hash function."""
        if isinstance(key, str):
            return (sum(ord(c) for c in key) * 17) % self.capacity
        return (key * 17) % self.capacity
    
    def insert(self, key, value):
        """Insert with cuckoo hashing."""
        for _ in range(self.max_iterations):
            # Try table1
            index1 = self._hash1(key)
            if self.table1[index1] is None:
                self.table1[index1] = (key, value)
                return True
            
            # Evict and try table2
            evicted_key, evicted_value = self.table1[index1]
            self.table1[index1] = (key, value)
            key, value = evicted_key, evicted_value
            
            # Try table2
            index2 = self._hash2(key)
            if self.table2[index2] is None:
                self.table2[index2] = (key, value)
                return True
            
            # Evict from table2 and continue
            evicted_key, evicted_value = self.table2[index2]
            self.table2[index2] = (key, value)
            key, value = evicted_key, evicted_value
        
        # Rehash if too many iterations
        raise RuntimeError("Rehash needed - cycle detected")
    
    def get(self, key):
        """Get value by key."""
        index1 = self._hash1(key)
        if self.table1[index1] is not None and self.table1[index1][0] == key:
            return self.table1[index1][1]
        
        index2 = self._hash2(key)
        if self.table2[index2] is not None and self.table2[index2][0] == key:
            return self.table2[index2][1]
        
        return None


# ============================================================================
# HASH FUNCTIONS
# ============================================================================

def djb2_hash(key):
    """DJB2 hash function."""
    hash_value = 5381
    for char in str(key):
        hash_value = ((hash_value << 5) + hash_value) + ord(char)
    return hash_value

def sdbm_hash(key):
    """SDBM hash function."""
    hash_value = 0
    for char in str(key):
        hash_value = ord(char) + (hash_value << 6) + (hash_value << 16) - hash_value
    return hash_value

def fnv_hash(key):
    """FNV-1a hash function."""
    hash_value = 2166136261
    for char in str(key):
        hash_value ^= ord(char)
        hash_value = (hash_value * 16777619) & 0xFFFFFFFF
    return hash_value

print("\nHASH FUNCTIONS")
print("=" * 60)
test_key = "hello"
print(f"Key: '{test_key}'")
print(f"DJB2 hash: {djb2_hash(test_key)}")
print(f"SDBM hash: {sdbm_hash(test_key)}")
print(f"FNV hash: {fnv_hash(test_key)}")
print("-" * 60)


# ============================================================================
# CONSISTENT HASHING
# ============================================================================

import hashlib

class ConsistentHash:
    """
    Consistent Hashing: Used in distributed systems.
    """
    def __init__(self, nodes=None, replicas=3):
        self.replicas = replicas
        self.ring = {}
        self.sorted_keys = []
        
        if nodes:
            for node in nodes:
                self.add_node(node)
    
    def _hash(self, key):
        """Hash function using MD5."""
        return int(hashlib.md5(key.encode()).hexdigest(), 16)
    
    def add_node(self, node):
        """Add node to hash ring."""
        for i in range(self.replicas):
            key = self._hash(f"{node}:{i}")
            self.ring[key] = node
            self.sorted_keys.append(key)
        
        self.sorted_keys.sort()
    
    def remove_node(self, node):
        """Remove node from hash ring."""
        for i in range(self.replicas):
            key = self._hash(f"{node}:{i}")
            del self.ring[key]
            self.sorted_keys.remove(key)
    
    def get_node(self, key):
        """Get node for given key."""
        if not self.ring:
            return None
        
        hash_key = self._hash(key)
        
        # Find first node >= hash_key
        for ring_key in self.sorted_keys:
            if ring_key >= hash_key:
                return self.ring[ring_key]
        
        # Wrap around to first node
        return self.ring[self.sorted_keys[0]]

print("\nCONSISTENT HASHING")
print("=" * 60)
ch = ConsistentHash(["node1", "node2", "node3"])
test_keys = ["key1", "key2", "key3", "key4", "key5"]
print("Key to Node mapping:")
for key in test_keys:
    node = ch.get_node(key)
    print(f"{key} -> {node}")
print("-" * 60)


# ============================================================================
# LRU CACHE (Using Hash Table + Doubly Linked List)
# ============================================================================

class LRUCacheNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    """
    LRU Cache implementation using hash table and doubly linked list.
    
    Time Complexity: O(1) for both get and put
    """
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.head = LRUCacheNode(0, 0)
        self.tail = LRUCacheNode(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def _add_node(self, node):
        """Add node right after head."""
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
    
    def _remove_node(self, node):
        """Remove node from list."""
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node
    
    def _move_to_head(self, node):
        """Move node to head."""
        self._remove_node(node)
        self._add_node(node)
    
    def get(self, key):
        """Get value by key."""
        node = self.cache.get(key)
        if not node:
            return -1
        
        self._move_to_head(node)
        return node.value
    
    def put(self, key, value):
        """Put key-value pair."""
        node = self.cache.get(key)
        
        if not node:
            new_node = LRUCacheNode(key, value)
            
            if len(self.cache) >= self.capacity:
                # Remove tail
                tail = self.tail.prev
                self._remove_node(tail)
                del self.cache[tail.key]
            
            self.cache[key] = new_node
            self._add_node(new_node)
        else:
            node.value = value
            self._move_to_head(node)

print("\nLRU CACHE")
print("=" * 60)
lru = LRUCache(3)
lru.put(1, 1)
lru.put(2, 2)
lru.put(3, 3)
print(f"Get key 2: {lru.get(2)}")
lru.put(4, 4)  # Evicts key 1
print(f"Get key 1: {lru.get(1)}")  # Returns -1 (evicted)
print(f"Get key 3: {lru.get(3)}")
print(f"Get key 4: {lru.get(4)}")
print("-" * 60)

