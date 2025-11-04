"""
DAY 15-17: Linear Algebra for DSA
==================================

Topics Covered:
- Vectors and matrices
- Matrix operations
- DSA problems involving matrices and vectors
- Matrix-based algorithms
"""

# ============================================================================
# VECTOR OPERATIONS
# ============================================================================

class Vector:
    """Vector class for mathematical operations."""
    def __init__(self, components):
        self.components = components
        self.dimension = len(components)
    
    def __add__(self, other):
        """Vector addition."""
        if self.dimension != other.dimension:
            raise ValueError("Vectors must have same dimension")
        return Vector([a + b for a, b in zip(self.components, other.components)])
    
    def __sub__(self, other):
        """Vector subtraction."""
        if self.dimension != other.dimension:
            raise ValueError("Vectors must have same dimension")
        return Vector([a - b for a, b in zip(self.components, other.components)])
    
    def dot_product(self, other):
        """Calculate dot product."""
        if self.dimension != other.dimension:
            raise ValueError("Vectors must have same dimension")
        return sum(a * b for a, b in zip(self.components, other.components))
    
    def magnitude(self):
        """Calculate vector magnitude."""
        return sum(x ** 2 for x in self.components) ** 0.5
    
    def scalar_multiply(self, scalar):
        """Multiply vector by scalar."""
        return Vector([x * scalar for x in self.components])
    
    def __str__(self):
        return f"Vector{self.components}"

print("=" * 60)
print("VECTOR OPERATIONS")
print("=" * 60)
v1 = Vector([1, 2, 3])
v2 = Vector([4, 5, 6])
print(f"v1: {v1}")
print(f"v2: {v2}")
print(f"v1 + v2: {v1 + v2}")
print(f"v1 · v2 (dot product): {v1.dot_product(v2)}")
print(f"|v1| (magnitude): {v1.magnitude():.2f}")
print("-" * 60)


# ============================================================================
# MATRIX OPERATIONS
# ============================================================================

class Matrix:
    """Matrix class for mathematical operations."""
    def __init__(self, data):
        """
        Initialize matrix.
        
        Args:
            data: 2D list representing matrix
        """
        if not data or not all(len(row) == len(data[0]) for row in data):
            raise ValueError("Invalid matrix dimensions")
        self.data = data
        self.rows = len(data)
        self.cols = len(data[0])
    
    def __add__(self, other):
        """Matrix addition."""
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Matrices must have same dimensions")
        result = [[self.data[i][j] + other.data[i][j] 
                  for j in range(self.cols)] 
                  for i in range(self.rows)]
        return Matrix(result)
    
    def __mul__(self, other):
        """Matrix multiplication."""
        if self.cols != other.rows:
            raise ValueError("Cannot multiply: incompatible dimensions")
        
        result = [[0 for _ in range(other.cols)] for _ in range(self.rows)]
        for i in range(self.rows):
            for j in range(other.cols):
                for k in range(self.cols):
                    result[i][j] += self.data[i][k] * other.data[k][j]
        return Matrix(result)
    
    def transpose(self):
        """Transpose matrix."""
        result = [[self.data[j][i] for j in range(self.rows)] 
                 for i in range(self.cols)]
        return Matrix(result)
    
    def scalar_multiply(self, scalar):
        """Multiply matrix by scalar."""
        result = [[self.data[i][j] * scalar 
                  for j in range(self.cols)] 
                  for i in range(self.rows)]
        return Matrix(result)
    
    def __str__(self):
        return '\n'.join([' '.join(map(str, row)) for row in self.data])

print("\nMATRIX OPERATIONS")
print("=" * 60)
m1 = Matrix([[1, 2], [3, 4]])
m2 = Matrix([[5, 6], [7, 8]])
print("Matrix m1:")
print(m1)
print("\nMatrix m2:")
print(m2)
print("\nm1 + m2:")
print(m1 + m2)
print("\nm1 * m2:")
print(m1 * m2)
print("\nm1 transpose:")
print(m1.transpose())
print("-" * 60)


# ============================================================================
# MATRIX DSA PROBLEMS
# ============================================================================

# Problem 1: Rotate Matrix 90 Degrees
def rotate_matrix_90(matrix):
    """
    Rotate matrix 90 degrees clockwise.
    
    Time Complexity: O(n²)
    Space Complexity: O(1) - in-place
    """
    n = len(matrix)
    # Transpose and reverse each row
    for i in range(n):
        for j in range(i, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    
    # Reverse each row
    for i in range(n):
        matrix[i].reverse()
    
    return matrix

print("\nROTATE MATRIX 90 DEGREES")
print("=" * 60)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("Original:")
for row in matrix:
    print(row)
rotated = rotate_matrix_90([row[:] for row in matrix])  # Copy
print("Rotated 90° clockwise:")
for row in rotated:
    print(row)
print("-" * 60)


# Problem 2: Spiral Matrix Traversal
def spiral_matrix(matrix):
    """
    Traverse matrix in spiral order.
    
    Time Complexity: O(m * n)
    Space Complexity: O(1) excluding output
    """
    if not matrix:
        return []
    
    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    
    while top <= bottom and left <= right:
        # Traverse right
        for j in range(left, right + 1):
            result.append(matrix[top][j])
        top += 1
        
        # Traverse down
        for i in range(top, bottom + 1):
            result.append(matrix[i][right])
        right -= 1
        
        # Traverse left
        if top <= bottom:
            for j in range(right, left - 1, -1):
                result.append(matrix[bottom][j])
            bottom -= 1
        
        # Traverse up
        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1
    
    return result

print("\nSPIRAL MATRIX TRAVERSAL")
print("=" * 60)
matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
print("Matrix:")
for row in matrix:
    print(row)
print(f"Spiral order: {spiral_matrix(matrix)}")
print("-" * 60)


# Problem 3: Set Matrix Zeros
def set_matrix_zeros(matrix):
    """
    If an element is 0, set entire row and column to 0.
    
    Time Complexity: O(m * n)
    Space Complexity: O(1)
    """
    rows, cols = len(matrix), len(matrix[0])
    first_row_zero = any(matrix[0][j] == 0 for j in range(cols))
    first_col_zero = any(matrix[i][0] == 0 for i in range(rows))
    
    # Mark zeros in first row and column
    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][j] == 0:
                matrix[i][0] = 0
                matrix[0][j] = 0
    
    # Set zeros based on markers
    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i][0] == 0 or matrix[0][j] == 0:
                matrix[i][j] = 0
    
    # Set first row and column
    if first_row_zero:
        for j in range(cols):
            matrix[0][j] = 0
    if first_col_zero:
        for i in range(rows):
            matrix[i][0] = 0
    
    return matrix

print("\nSET MATRIX ZEROS")
print("=" * 60)
matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
print("Original:")
for row in matrix:
    print(row)
result = set_matrix_zeros([row[:] for row in matrix])
print("After setting zeros:")
for row in result:
    print(row)
print("-" * 60)


# Problem 4: Search in 2D Matrix (Sorted)
def search_matrix(matrix, target):
    """
    Search target in sorted 2D matrix.
    
    Each row is sorted, and first element of row > last element of previous row.
    
    Time Complexity: O(log(m * n))
    Space Complexity: O(1)
    """
    if not matrix:
        return False
    
    rows, cols = len(matrix), len(matrix[0])
    left, right = 0, rows * cols - 1
    
    while left <= right:
        mid = (left + right) // 2
        row, col = mid // cols, mid % cols
        mid_value = matrix[row][col]
        
        if mid_value == target:
            return True
        elif mid_value < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return False

print("\nSEARCH IN SORTED 2D MATRIX")
print("=" * 60)
matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
target = 3
print("Matrix:")
for row in matrix:
    print(row)
print(f"Search {target}: {search_matrix(matrix, target)}")
print("-" * 60)


# Problem 5: Matrix Diagonal Traversal
def diagonal_traverse(matrix):
    """
    Traverse matrix diagonally (up-right, down-left).
    
    Time Complexity: O(m * n)
    Space Complexity: O(1) excluding output
    """
    if not matrix:
        return []
    
    rows, cols = len(matrix), len(matrix[0])
    result = []
    going_up = True
    row = col = 0
    
    while len(result) < rows * cols:
        result.append(matrix[row][col])
        
        if going_up:
            if col == cols - 1:
                row += 1
                going_up = False
            elif row == 0:
                col += 1
                going_up = False
            else:
                row -= 1
                col += 1
        else:
            if row == rows - 1:
                col += 1
                going_up = True
            elif col == 0:
                row += 1
                going_up = True
            else:
                row += 1
                col -= 1
    
    return result

print("\nDIAGONAL MATRIX TRAVERSAL")
print("=" * 60)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("Matrix:")
for row in matrix:
    print(row)
print(f"Diagonal traverse: {diagonal_traverse(matrix)}")
print("-" * 60)

