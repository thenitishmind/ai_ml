"""
DAY 41-42: Tree Basics
======================

Topics Covered:
- Binary Tree implementation
- Tree traversals (DFS, BFS)
- Tree properties
- Binary Search Tree
"""

# ============================================================================
# BINARY TREE NODE AND IMPLEMENTATION
# ============================================================================

class TreeNode:
    """Binary tree node."""
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinaryTree:
    """Binary Tree implementation."""
    def __init__(self, root_value):
        self.root = TreeNode(root_value)
    
    def insert(self, value):
        """Insert value using level-order insertion."""
        if not self.root:
            self.root = TreeNode(value)
            return
        
        queue = [self.root]
        while queue:
            node = queue.pop(0)
            
            if not node.left:
                node.left = TreeNode(value)
                return
            elif not node.right:
                node.right = TreeNode(value)
                return
            else:
                queue.append(node.left)
                queue.append(node.right)

print("=" * 60)
print("BINARY TREE")
print("=" * 60)
tree = BinaryTree(1)
tree.insert(2)
tree.insert(3)
tree.insert(4)
tree.insert(5)
print("Tree created with root:", tree.root.value)
print("-" * 60)


# ============================================================================
# TREE TRAVERSALS - DEPTH FIRST SEARCH
# ============================================================================

def preorder_traversal(root):
    """
    Preorder: Root -> Left -> Right
    
    Time Complexity: O(n)
    """
    if not root:
        return []
    return [root.value] + preorder_traversal(root.left) + preorder_traversal(root.right)

def inorder_traversal(root):
    """
    Inorder: Left -> Root -> Right
    
    Time Complexity: O(n)
    """
    if not root:
        return []
    return inorder_traversal(root.left) + [root.value] + inorder_traversal(root.right)

def postorder_traversal(root):
    """
    Postorder: Left -> Right -> Root
    
    Time Complexity: O(n)
    """
    if not root:
        return []
    return postorder_traversal(root.left) + postorder_traversal(root.right) + [root.value]

print("\nTREE TRAVERSALS (DFS)")
print("=" * 60)
# Create tree:      1
#                  / \
#                 2   3
#                / \
#               4   5
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

print(f"Preorder: {preorder_traversal(root)}")
print(f"Inorder: {inorder_traversal(root)}")
print(f"Postorder: {postorder_traversal(root)}")
print("-" * 60)


# ============================================================================
# BREADTH FIRST SEARCH (LEVEL ORDER TRAVERSAL)
# ============================================================================

def level_order_traversal(root):
    """
    Level order: Visit nodes level by level.
    
    Time Complexity: O(n)
    Space Complexity: O(n) for queue
    """
    if not root:
        return []
    
    result = []
    queue = [root]
    
    while queue:
        node = queue.pop(0)
        result.append(node.value)
        
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    
    return result

def level_order_traversal_levels(root):
    """Level order with levels separated."""
    if not root:
        return []
    
    result = []
    queue = [root]
    
    while queue:
        level_size = len(queue)
        level = []
        
        for _ in range(level_size):
            node = queue.pop(0)
            level.append(node.value)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        result.append(level)
    
    return result

print("\nBREADTH FIRST SEARCH")
print("=" * 60)
print(f"Level order: {level_order_traversal(root)}")
print(f"Level order (by levels): {level_order_traversal_levels(root)}")
print("-" * 60)


# ============================================================================
# TREE PROPERTIES
# ============================================================================

def tree_height(root):
    """
    Calculate height of tree.
    
    Time Complexity: O(n)
    """
    if not root:
        return -1
    
    return 1 + max(tree_height(root.left), tree_height(root.right))

def tree_size(root):
    """
    Calculate number of nodes.
    
    Time Complexity: O(n)
    """
    if not root:
        return 0
    
    return 1 + tree_size(root.left) + tree_size(root.right)

def is_balanced(root):
    """
    Check if tree is balanced (height difference <= 1).
    
    Time Complexity: O(n)
    """
    def check_balance(node):
        if not node:
            return 0, True
        
        left_height, left_balanced = check_balance(node.left)
        right_height, right_balanced = check_balance(node.right)
        
        height = 1 + max(left_height, right_height)
        balanced = left_balanced and right_balanced and abs(left_height - right_height) <= 1
        
        return height, balanced
    
    _, balanced = check_balance(root)
    return balanced

def is_symmetric(root):
    """
    Check if tree is symmetric.
    
    Time Complexity: O(n)
    """
    def is_mirror(left, right):
        if not left and not right:
            return True
        if not left or not right:
            return False
        return (left.value == right.value and
                is_mirror(left.left, right.right) and
                is_mirror(left.right, right.left))
    
    if not root:
        return True
    return is_mirror(root.left, root.right)

print("\nTREE PROPERTIES")
print("=" * 60)
print(f"Height: {tree_height(root)}")
print(f"Size: {tree_size(root)}")
print(f"Is balanced: {is_balanced(root)}")
print(f"Is symmetric: {is_symmetric(root)}")
print("-" * 60)


# ============================================================================
# BINARY SEARCH TREE (BST)
# ============================================================================

class BSTNode:
    """BST Node."""
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinarySearchTree:
    """
    Binary Search Tree implementation.
    
    Time Complexity:
    - Insert: O(h) where h is height, O(log n) for balanced
    - Search: O(h)
    - Delete: O(h)
    """
    def __init__(self):
        self.root = None
    
    def insert(self, value):
        """Insert value into BST."""
        self.root = self._insert_recursive(self.root, value)
    
    def _insert_recursive(self, node, value):
        if not node:
            return BSTNode(value)
        
        if value < node.value:
            node.left = self._insert_recursive(node.left, value)
        elif value > node.value:
            node.right = self._insert_recursive(node.right, value)
        
        return node
    
    def search(self, value):
        """Search for value in BST."""
        return self._search_recursive(self.root, value)
    
    def _search_recursive(self, node, value):
        if not node:
            return False
        
        if node.value == value:
            return True
        elif value < node.value:
            return self._search_recursive(node.left, value)
        else:
            return self._search_recursive(node.right, value)
    
    def delete(self, value):
        """Delete value from BST."""
        self.root = self._delete_recursive(self.root, value)
    
    def _delete_recursive(self, node, value):
        if not node:
            return None
        
        if value < node.value:
            node.left = self._delete_recursive(node.left, value)
        elif value > node.value:
            node.right = self._delete_recursive(node.right, value)
        else:
            # Node to delete found
            if not node.left:
                return node.right
            elif not node.right:
                return node.left
            
            # Node has two children: find inorder successor
            min_node = self._find_min(node.right)
            node.value = min_node.value
            node.right = self._delete_recursive(node.right, min_node.value)
        
        return node
    
    def _find_min(self, node):
        """Find minimum node in subtree."""
        while node.left:
            node = node.left
        return node
    
    def inorder(self):
        """Get inorder traversal (sorted order)."""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.value)
            self._inorder_recursive(node.right, result)

print("\nBINARY SEARCH TREE")
print("=" * 60)
bst = BinarySearchTree()
values = [50, 30, 70, 20, 40, 60, 80]
for val in values:
    bst.insert(val)

print(f"Inserted values: {values}")
print(f"Inorder traversal (sorted): {bst.inorder()}")
print(f"Search 40: {bst.search(40)}")
print(f"Search 100: {bst.search(100)}")
bst.delete(30)
print(f"After deleting 30: {bst.inorder()}")
print("-" * 60)


# ============================================================================
# TREE VALIDATION
# ============================================================================

def is_valid_bst(root):
    """
    Validate if tree is a valid BST.
    
    Time Complexity: O(n)
    """
    def validate(node, min_val, max_val):
        if not node:
            return True
        
        if node.value <= min_val or node.value >= max_val:
            return False
        
        return (validate(node.left, min_val, node.value) and
                validate(node.right, node.value, max_val))
    
    return validate(root, float('-inf'), float('inf'))

print("\nBST VALIDATION")
print("=" * 60)
valid_bst = BSTNode(2)
valid_bst.left = BSTNode(1)
valid_bst.right = BSTNode(3)

invalid_bst = BSTNode(5)
invalid_bst.left = BSTNode(1)
invalid_bst.right = BSTNode(4)
invalid_bst.right.left = BSTNode(3)
invalid_bst.right.right = BSTNode(6)

print(f"Valid BST check: {is_valid_bst(valid_bst)}")
print(f"Invalid BST check: {is_valid_bst(invalid_bst)}")
print("-" * 60)

