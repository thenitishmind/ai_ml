"""
DAY 10-12: OOP Concepts - Implementing Data Structures with Classes
=====================================================================

Topics Covered:
- Classes and objects
- Inheritance and polymorphism
- Encapsulation
- Implementing stack, queue, and other data structures
"""

# ============================================================================
# STACK: LIFO (Last In First Out) Data Structure
# ============================================================================

class Stack:
    """
    Stack implementation using list.
    
    Operations:
    - push(): O(1)
    - pop(): O(1)
    - peek(): O(1)
    - is_empty(): O(1)
    """
    def __init__(self):
        self.items = []
    
    def push(self, item):
        """Add element to top of stack."""
        self.items.append(item)
    
    def pop(self):
        """Remove and return top element."""
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items.pop()
    
    def peek(self):
        """Return top element without removing."""
        if self.is_empty():
            return None
        return self.items[-1]
    
    def is_empty(self):
        """Check if stack is empty."""
        return len(self.items) == 0
    
    def size(self):
        """Return size of stack."""
        return len(self.items)
    
    def __str__(self):
        return str(self.items)

print("=" * 60)
print("STACK IMPLEMENTATION")
print("=" * 60)
stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)
print(f"Stack: {stack}")
print(f"Peek: {stack.peek()}")
print(f"Pop: {stack.pop()}")
print(f"Stack after pop: {stack}")
print("-" * 60)


# Problem: Balanced Parentheses using Stack
def is_balanced(expression):
    """
    Check if parentheses are balanced using stack.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = Stack()
    pairs = {')': '(', '}': '{', ']': '['}
    
    for char in expression:
        if char in pairs.values():  # Opening bracket
            stack.push(char)
        elif char in pairs.keys():  # Closing bracket
            if stack.is_empty() or stack.pop() != pairs[char]:
                return False
    
    return stack.is_empty()

expressions = ["()", "()[]{}", "(]", "([)]", "{[]}"]
print("\nBALANCED PARENTHESES")
print("=" * 60)
for expr in expressions:
    print(f"'{expr}' is balanced: {is_balanced(expr)}")
print("-" * 60)


# ============================================================================
# QUEUE: FIFO (First In First Out) Data Structure
# ============================================================================

class Queue:
    """
    Queue implementation using list.
    
    Operations:
    - enqueue(): O(1) amortized
    - dequeue(): O(n) - can be optimized with collections.deque
    - front(): O(1)
    - is_empty(): O(1)
    """
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        """Add element to rear of queue."""
        self.items.append(item)
    
    def dequeue(self):
        """Remove and return front element."""
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.items.pop(0)
    
    def front(self):
        """Return front element without removing."""
        if self.is_empty():
            return None
        return self.items[0]
    
    def is_empty(self):
        """Check if queue is empty."""
        return len(self.items) == 0
    
    def size(self):
        """Return size of queue."""
        return len(self.items)
    
    def __str__(self):
        return str(self.items)

print("\nQUEUE IMPLEMENTATION")
print("=" * 60)
queue = Queue()
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)
print(f"Queue: {queue}")
print(f"Front: {queue.front()}")
print(f"Dequeue: {queue.dequeue()}")
print(f"Queue after dequeue: {queue}")
print("-" * 60)


# Optimized Queue using collections.deque
from collections import deque

class OptimizedQueue:
    """Queue with O(1) dequeue using deque."""
    def __init__(self):
        self.items = deque()
    
    def enqueue(self, item):
        self.items.append(item)
    
    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.items.popleft()
    
    def front(self):
        if self.is_empty():
            return None
        return self.items[0]
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)


# ============================================================================
# CIRCULAR QUEUE: Efficient Queue Implementation
# ============================================================================

class CircularQueue:
    """
    Circular Queue implementation with fixed size.
    
    Operations:
    - enqueue(): O(1)
    - dequeue(): O(1)
    """
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = [None] * capacity
        self.front = 0
        self.rear = -1
        self.size = 0
    
    def enqueue(self, item):
        """Add element to queue."""
        if self.is_full():
            raise OverflowError("Queue is full")
        
        self.rear = (self.rear + 1) % self.capacity
        self.items[self.rear] = item
        self.size += 1
    
    def dequeue(self):
        """Remove and return front element."""
        if self.is_empty():
            raise IndexError("Queue is empty")
        
        item = self.items[self.front]
        self.items[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return item
    
    def is_empty(self):
        return self.size == 0
    
    def is_full(self):
        return self.size == self.capacity
    
    def peek(self):
        if self.is_empty():
            return None
        return self.items[self.front]


# ============================================================================
# LINKED LIST: Dynamic Data Structure
# ============================================================================

class Node:
    """Node class for linked list."""
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    """
    Singly Linked List implementation.
    
    Operations:
    - append(): O(n)
    - prepend(): O(1)
    - delete(): O(n)
    - search(): O(n)
    """
    def __init__(self):
        self.head = None
        self.length = 0
    
    def prepend(self, data):
        """Add element at the beginning."""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.length += 1
    
    def append(self, data):
        """Add element at the end."""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self.length += 1
    
    def delete(self, data):
        """Delete first occurrence of data."""
        if self.head is None:
            return False
        
        if self.head.data == data:
            self.head = self.head.next
            self.length -= 1
            return True
        
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self.length -= 1
                return True
            current = current.next
        
        return False
    
    def search(self, data):
        """Search for data in list."""
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False
    
    def display(self):
        """Display all elements."""
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements
    
    def __str__(self):
        return str(self.display())

print("\nLINKED LIST IMPLEMENTATION")
print("=" * 60)
ll = LinkedList()
ll.append(1)
ll.append(2)
ll.append(3)
ll.prepend(0)
print(f"Linked List: {ll}")
print(f"Search 2: {ll.search(2)}")
print(f"Delete 2: {ll.delete(2)}")
print(f"Linked List after delete: {ll}")
print("-" * 60)


# ============================================================================
# DOUBLY LINKED LIST
# ============================================================================

class DoublyNode:
    """Node for doubly linked list."""
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    """Doubly Linked List implementation."""
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0
    
    def append(self, data):
        """Add element at the end."""
        new_node = DoublyNode(data)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
        self.length += 1
    
    def display_forward(self):
        """Display from head to tail."""
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements
    
    def display_backward(self):
        """Display from tail to head."""
        elements = []
        current = self.tail
        while current:
            elements.append(current.data)
            current = current.prev
        return elements


# ============================================================================
# PRIORITY QUEUE: Using Heap
# ============================================================================

import heapq

class PriorityQueue:
    """
    Priority Queue implementation using heapq.
    
    Operations:
    - push(): O(log n)
    - pop(): O(log n)
    - peek(): O(1)
    """
    def __init__(self):
        self.heap = []
    
    def push(self, item, priority):
        """Add item with priority."""
        heapq.heappush(self.heap, (priority, item))
    
    def pop(self):
        """Remove and return highest priority item."""
        if self.is_empty():
            raise IndexError("Priority queue is empty")
        priority, item = heapq.heappop(self.heap)
        return item
    
    def peek(self):
        """Return highest priority item without removing."""
        if self.is_empty():
            return None
        return self.heap[0][1]
    
    def is_empty(self):
        return len(self.heap) == 0
    
    def size(self):
        return len(self.heap)

print("\nPRIORITY QUEUE IMPLEMENTATION")
print("=" * 60)
pq = PriorityQueue()
pq.push("Task 1", 3)
pq.push("Task 2", 1)
pq.push("Task 3", 2)
print(f"Peek: {pq.peek()}")
print(f"Pop: {pq.pop()}")
print(f"Pop: {pq.pop()}")
print("-" * 60)

