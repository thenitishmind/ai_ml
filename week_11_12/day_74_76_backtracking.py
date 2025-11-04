"""
DAY 74-76: Backtracking
========================

Topics Covered:
- N-Queens Problem
- Sudoku Solver
- Subset Generation
- Permutations
- Combination Sum
"""

# ============================================================================
# N-QUEENS PROBLEM
# ============================================================================

def is_safe(board, row, col, n):
    """Check if placing queen is safe."""
    # Check column
    for i in range(row):
        if board[i][col] == 'Q':
            return False
    
    # Check upper left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 'Q':
            return False
        i -= 1
        j -= 1
    
    # Check upper right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == 'Q':
            return False
        i -= 1
        j += 1
    
    return True

def solve_n_queens(n):
    """
    Solve N-Queens problem using backtracking.
    
    Time Complexity: O(n!)
    """
    board = [['.' for _ in range(n)] for _ in range(n)]
    solutions = []
    
    def backtrack(row):
        if row == n:
            solutions.append([''.join(row) for row in board])
            return
        
        for col in range(n):
            if is_safe(board, row, col, n):
                board[row][col] = 'Q'
                backtrack(row + 1)
                board[row][col] = '.'  # Backtrack
    
    backtrack(0)
    return solutions

print("=" * 60)
print("N-QUEENS PROBLEM")
print("=" * 60)
n = 4
solutions = solve_n_queens(n)
print(f"Solutions for {n}-Queens: {len(solutions)}")
for i, sol in enumerate(solutions[:2], 1):
    print(f"\nSolution {i}:")
    for row in sol:
        print(row)
print("-" * 60)


# ============================================================================
# SUDOKU SOLVER
# ============================================================================

def is_valid_sudoku(board, row, col, num):
    """Check if placing num is valid."""
    # Check row
    for j in range(9):
        if board[row][j] == num:
            return False
    
    # Check column
    for i in range(9):
        if board[i][col] == num:
            return False
    
    # Check 3x3 box
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if board[i][j] == num:
                return False
    
    return True

def solve_sudoku(board):
    """Solve Sudoku using backtracking."""
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                for num in range(1, 10):
                    if is_valid_sudoku(board, i, j, num):
                        board[i][j] = num
                        if solve_sudoku(board):
                            return True
                        board[i][j] = 0  # Backtrack
                return False
    return True

print("\nSUDOKU SOLVER")
print("=" * 60)
sudoku = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]
solve_sudoku(sudoku)
print("Solved Sudoku:")
for row in sudoku:
    print(row)
print("-" * 60)


# ============================================================================
# SUBSET GENERATION
# ============================================================================

def generate_subsets(nums):
    """Generate all subsets using backtracking."""
    subsets = []
    
    def backtrack(start, current):
        subsets.append(current.copy())
        
        for i in range(start, len(nums)):
            current.append(nums[i])
            backtrack(i + 1, current)
            current.pop()  # Backtrack
    
    backtrack(0, [])
    return subsets

print("\nSUBSET GENERATION")
print("=" * 60)
nums = [1, 2, 3]
subsets = generate_subsets(nums)
print(f"Array: {nums}")
print(f"All subsets: {subsets}")
print("-" * 60)


# ============================================================================
# PERMUTATIONS
# ============================================================================

def generate_permutations(nums):
    """Generate all permutations."""
    permutations = []
    
    def backtrack(current):
        if len(current) == len(nums):
            permutations.append(current.copy())
            return
        
        for num in nums:
            if num not in current:
                current.append(num)
                backtrack(current)
                current.pop()  # Backtrack
    
    backtrack([])
    return permutations

print("\nPERMUTATIONS")
print("=" * 60)
nums = [1, 2, 3]
perms = generate_permutations(nums)
print(f"Array: {nums}")
print(f"All permutations: {perms}")
print("-" * 60)


# ============================================================================
# COMBINATION SUM
# ============================================================================

def combination_sum(candidates, target):
    """Find all unique combinations that sum to target."""
    combinations = []
    
    def backtrack(start, current, remaining):
        if remaining == 0:
            combinations.append(current.copy())
            return
        
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                continue
            
            current.append(candidates[i])
            backtrack(i, current, remaining - candidates[i])
            current.pop()  # Backtrack
    
    candidates.sort()
    backtrack(0, [], target)
    return combinations

print("\nCOMBINATION SUM")
print("=" * 60)
candidates = [2, 3, 6, 7]
target = 7
combs = combination_sum(candidates, target)
print(f"Candidates: {candidates}, Target: {target}")
print(f"Combinations: {combs}")
print("-" * 60)

