# 📚 100-Day DSA Program - Complete Code Repository

> **Comprehensive Data Structures and Algorithms learning program with day-wise Python code implementations**

## 📋 Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Required Extensions & Libraries](#required-extensions--libraries)
- [Installation & Setup](#installation--setup)
- [Project Structure](#project-structure)
- [Week-by-Week Breakdown](#week-by-week-breakdown)
- [How to Use](#how-to-use)
- [Learning Path](#learning-path)
- [Code Features](#code-features)
- [Examples](#examples)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

---

## 🎯 Overview

This repository contains a complete **100-day Data Structures and Algorithms (DSA)** learning program with ready-to-run Python code files. Each day's program includes:

- ✅ **Complete implementations** with detailed explanations
- ✅ **Time & Space complexity** analysis
- ✅ **Multiple solution approaches** (recursive/iterative/optimized)
- ✅ **Test cases** and working examples
- ✅ **Inline comments** explaining every algorithm step

### What You'll Learn

- Fundamental programming concepts
- Core data structures (Arrays, Lists, Stacks, Queues, Trees, Graphs)
- Essential algorithms (Sorting, Searching, Dynamic Programming)
- Advanced topics (Hash Tables, Trie, Segment Trees)
- Problem-solving techniques (Greedy, Backtracking, Divide & Conquer)
- Real-world applications and system design concepts

---

## 🔧 Prerequisites

Before starting, ensure you have:

### Required Knowledge
- Basic understanding of **Python programming**
- Familiarity with variables, functions, and basic data types
- Concepts of loops and conditionals
- No prior DSA knowledge required (we start from basics!)

### System Requirements
- **Python 3.7 or higher** installed
- Code editor or IDE (VS Code, PyCharm, etc.)
- Command line/terminal access

---

## 📦 Required Extensions & Libraries

### Core Python Libraries (Built-in)
These come with Python installation - **NO additional installation needed**:
- `collections` - For deque, defaultdict, Counter
- `heapq` - For heap operations
- `functools` - For reduce function
- `json` - For JSON operations
- `csv` - For CSV file handling
- `os` - For file operations
- `math` - For mathematical functions
- `random` - For random number generation
- `hashlib` - For hashing functions (MD5, SHA)

### Optional Libraries (Not Required)
Most code uses only built-in libraries. These are optional for enhanced functionality:
- **NumPy** - For advanced matrix operations (only if you want to use it instead of manual implementations)
  ```bash
  pip install numpy
  ```

### Recommended VS Code Extensions
If using Visual Studio Code, these extensions enhance your experience:

1. **Python** (by Microsoft)
   - Extension ID: `ms-python.python`
   - Provides: IntelliSense, linting, debugging

2. **Python Docstring Generator** (by Nils Werner)
   - Extension ID: `nilsvt.sphinx`
   - Helps with code documentation

3. **Code Runner** (by Jun Han)
   - Extension ID: `formulahendry.code-runner`
   - Run code snippets easily

4. **Better Comments** (by Aaron Bond)
   - Extension ID: `aaron-bond.better-comments`
   - Highlights important comments

---

## 🚀 Installation & Setup

### Step 1: Clone or Download Repository
```bash
# If using git
git clone <repository-url>
cd ai_ml

# Or simply download and extract the zip file
```

### Step 2: Verify Python Installation
```bash
# Check Python version (should be 3.7+)
python --version

# Or on some systems
python3 --version
```

### Step 3: Test Installation
```bash
# Run a test file to verify everything works
python week_1_2/day_1_3_python_basics.py
```

**Expected Output:** You should see various array operations and their results.

---

## 📁 Project Structure

```
ai_ml/
│
├── README.md                          # This file
├── ai_ml_100day_roadmap.md            # Original roadmap reference
│
├── week_1_2/                          # Days 1-14: Fundamentals
│   ├── day_1_3_python_basics.py      # Arrays, Linear Search, Basics
│   ├── day_4_6_data_structures.py    # Lists, Sets, Dictionaries
│   ├── day_7_9_functions_modules.py  # Recursion, Lambda
│   ├── day_10_12_oop_dsa.py          # Stack, Queue, Linked Lists
│   └── day_13_14_file_handling.py    # File I/O operations
│
├── week_3_4/                          # Days 15-28: Mathematics
│   ├── day_15_17_linear_algebra_dsa.py # Vectors, Matrices
│   ├── day_18_20_calculus_dsa.py     # Gradient Descent
│   ├── day_21_23_probability_dsa.py  # Randomized Algorithms
│   ├── day_24_26_statistics_dsa.py   # Statistics, Analysis
│   └── day_27_28_practice_review.py   # Combined Practice
│
├── week_5_6/                          # Days 29-42: Core Algorithms
│   ├── day_29_31_sorting_algorithms.py    # All Sorting Methods
│   ├── day_32_34_searching_algorithms.py  # Search Algorithms
│   ├── day_35_37_string_algorithms.py      # String Matching
│   ├── day_38_40_hash_tables.py            # Hash Tables
│   └── day_41_42_tree_basics.py           # Trees & BST
│
├── week_7_8/                          # Days 43-56: Advanced Structures
│   ├── day_43_45_advanced_trees.py    # AVL, Trie, Segment Tree
│   └── day_46_48_graph_algorithms.py  # Graph Algorithms
│
├── week_9_10/                         # Days 57-70: Dynamic Programming
│   └── day_57_59_dynamic_programming_basics.py  # DP Fundamentals
│
├── week_11_12/                        # Days 71-84: Problem Solving
│   ├── day_71_73_greedy_algorithms.py # Greedy Techniques
│   └── day_74_76_backtracking.py      # Backtracking
│
├── week_13_14/                        # Days 85-98: Advanced Topics
│   └── day_85_98_advanced_topics.py    # Dijkstra, Bit Manipulation
│
└── week_15/                           # Days 99-100: Capstone
    └── day_99_100_capstone_projects.py # Complex Projects
```

---

## 📖 Week-by-Week Breakdown

### **Week 1-2: Python & Programming Fundamentals** (Days 1-14)

**Focus:** Building strong foundation in Python and basic data structures

| Days | Topics | Key Concepts |
|------|--------|---------------|
| 1-3 | Python Basics | Variables, Conditionals, Loops, Arrays, Linear Search |
| 4-6 | Data Structures | Lists, Tuples, Sets, Dictionaries, String Operations |
| 7-9 | Functions & Recursion | Function Definition, Lambda, Recursion Patterns |
| 10-12 | OOP & DSA | Stack, Queue, Linked List, Priority Queue |
| 13-14 | File Handling | Reading/Writing Files, JSON, CSV, Error Handling |

**Files to Study:**
- `week_1_2/day_1_3_python_basics.py`
- `week_1_2/day_4_6_data_structures.py`
- `week_1_2/day_7_9_functions_modules.py`
- `week_1_2/day_10_12_oop_dsa.py`
- `week_1_2/day_13_14_file_handling.py`

---

### **Week 3-4: Mathematics for DSA** (Days 15-28)

**Focus:** Mathematical concepts essential for understanding algorithms

| Days | Topics | Key Concepts |
|------|--------|---------------|
| 15-17 | Linear Algebra | Vectors, Matrices, Matrix Operations, Rotations |
| 18-20 | Calculus | Derivatives, Gradients, Optimization, Newton's Method |
| 21-23 | Probability | Randomized Algorithms, Monte Carlo, Sampling |
| 24-26 | Statistics | Mean, Median, Variance, Correlation, Outliers |
| 27-28 | Practice & Review | Combined Problems, Integration Exercises |

**Files to Study:**
- `week_3_4/day_15_17_linear_algebra_dsa.py`
- `week_3_4/day_18_20_calculus_dsa.py`
- `week_3_4/day_21_23_probability_dsa.py`
- `week_3_4/day_24_26_statistics_dsa.py`
- `week_3_4/day_27_28_practice_review.py`

---

### **Week 5-6: Core Algorithms** (Days 29-42)

**Focus:** Essential sorting, searching, and data manipulation algorithms

| Days | Topics | Key Concepts |
|------|--------|---------------|
| 29-31 | Sorting Algorithms | Bubble, Selection, Insertion, Merge, Quick, Heap Sort |
| 32-34 | Searching Algorithms | Linear, Binary, Ternary, Jump, Interpolation Search |
| 35-37 | String Algorithms | KMP, Rabin-Karp, LCS, Edit Distance, Anagrams |
| 38-40 | Hash Tables | Chaining, Linear Probing, Consistent Hashing, LRU Cache |
| 41-42 | Tree Basics | Binary Tree, BST, Traversals (DFS, BFS) |

**Files to Study:**
- `week_5_6/day_29_31_sorting_algorithms.py`
- `week_5_6/day_32_34_searching_algorithms.py`
- `week_5_6/day_35_37_string_algorithms.py`
- `week_5_6/day_38_40_hash_tables.py`
- `week_5_6/day_41_42_tree_basics.py`

---

### **Week 7-8: Advanced Data Structures** (Days 43-56)

**Focus:** Advanced trees and graph algorithms

| Days | Topics | Key Concepts |
|------|--------|---------------|
| 43-45 | Advanced Trees | AVL Tree, Heap, Trie, Segment Tree |
| 46-48 | Graph Algorithms | BFS, DFS, Cycle Detection, Topological Sort |

**Files to Study:**
- `week_7_8/day_43_45_advanced_trees.py`
- `week_7_8/day_46_48_graph_algorithms.py`

---

### **Week 9-10: Dynamic Programming** (Days 57-70)

**Focus:** Mastering dynamic programming techniques

| Days | Topics | Key Concepts |
|------|--------|---------------|
| 57-59 | DP Basics | Memoization, Tabulation, Fibonacci, LCS, Knapsack |
| 60-62 | Advanced DP | Longest Increasing Subsequence, DP on Trees |

**Files to Study:**
- `week_9_10/day_57_59_dynamic_programming_basics.py`

---

### **Week 11-12: Problem-Solving Techniques** (Days 71-84)

**Focus:** Greedy algorithms and backtracking

| Days | Topics | Key Concepts |
|------|--------|---------------|
| 71-73 | Greedy Algorithms | Activity Selection, Fractional Knapsack, MST |
| 74-76 | Backtracking | N-Queens, Sudoku, Subsets, Permutations |

**Files to Study:**
- `week_11_12/day_71_73_greedy_algorithms.py`
- `week_11_12/day_74_76_backtracking.py`

---

### **Week 13-14: Advanced Topics** (Days 85-98)

**Focus:** Advanced algorithms and optimization techniques

| Days | Topics | Key Concepts |
|------|--------|---------------|
| 85-98 | Advanced Topics | Dijkstra, Floyd-Warshall, Bit Manipulation, Fenwick Tree |

**Files to Study:**
- `week_13_14/day_85_98_advanced_topics.py`

---

### **Week 15: Capstone Projects** (Days 99-100)

**Focus:** Real-world complex problem solving

| Days | Topics | Projects |
|------|--------|----------|
| 99-100 | Capstone | LRU Cache, Merge K Lists, Twitter Design, Word Search |

**Files to Study:**
- `week_15/day_99_100_capstone_projects.py`

---

## 🎓 How to Use

### Method 1: Run Individual Files

```bash
# Navigate to the directory
cd week_1_2

# Run a specific day's code
python day_1_3_python_basics.py
```

### Method 2: Study Week-by-Week

1. **Start with Week 1-2** - Build fundamentals
2. **Follow day order** - Each day builds on previous concepts
3. **Run and modify code** - Experiment with different inputs
4. **Read comments** - Every algorithm is thoroughly explained

### Method 3: Interactive Learning

```python
# Example: Run code and modify it
python week_1_2/day_1_3_python_basics.py

# Then open the file in your editor and:
# 1. Change test cases
# 2. Try different inputs
# 3. Modify algorithms
# 4. Add your own problems
```

### Method 4: Use as Reference

- **Lookup specific algorithms** - Find sorting? Go to `week_5_6/day_29_31_sorting_algorithms.py`
- **Understand data structures** - Need hash table? Check `week_5_6/day_38_40_hash_tables.py`
- **Learn patterns** - Study DP patterns in `week_9_10/day_57_59_dynamic_programming_basics.py`

---

## 🗺️ Learning Path

### For Complete Beginners

1. **Week 1-2**: Master Python basics (Days 1-14)
2. **Week 3-4**: Understand math concepts (Days 15-28)
3. **Week 5-6**: Learn core algorithms (Days 29-42)
4. **Week 7-8**: Study advanced structures (Days 43-56)
5. **Week 9-10**: Master Dynamic Programming (Days 57-70)
6. **Week 11-12**: Learn problem-solving techniques (Days 71-84)
7. **Week 13-14**: Explore advanced topics (Days 85-98)
8. **Week 15**: Complete capstone projects (Days 99-100)

### For Intermediate Learners

- **Skip Week 1-2** if you're comfortable with Python
- **Focus on Week 5-6** for core algorithms
- **Deep dive into Week 9-10** for DP mastery
- **Practice Week 11-12** for interview preparation

### For Advanced Learners

- Use as **quick reference** for algorithm implementations
- **Focus on Week 13-14** and **Week 15** for advanced problems
- **Modify and optimize** existing solutions

---

## ✨ Code Features

### 1. **Comprehensive Comments**
Every algorithm includes:
```python
"""
Algorithm description
Time Complexity: O(...)
Space Complexity: O(...)
"""
```

### 2. **Multiple Implementations**
Compare different approaches:
- Recursive vs Iterative
- Naive vs Optimized
- Memoization vs Tabulation

### 3. **Real Examples**
Every function includes:
- Working test cases
- Sample inputs and outputs
- Edge case handling

### 4. **Complexity Analysis**
Understand performance:
- Time complexity for all operations
- Space complexity analysis
- Comparison tables

---

## 💡 Examples

### Example 1: Running a Sorting Algorithm

```bash
# Run sorting algorithms file
python week_5_6/day_29_31_sorting_algorithms.py

# Output shows:
# - All sorting algorithms (Bubble, Merge, Quick, etc.)
# - Test cases with different arrays
# - Performance comparison
```

### Example 2: Understanding Binary Search

```python
# Open file
week_5_6/day_32_34_searching_algorithms.py

# Find binary_search_iterative function
# Study the code with comments
# Modify test cases
# Run to see results
```

### Example 3: Learning Dynamic Programming

```python
# Week 9-10: Dynamic Programming
python week_9_10/day_57_59_dynamic_programming_basics.py

# Compare:
# - Memoization approach
# - Tabulation approach
# - Optimized space approach
```

---

## 🔍 File Matching Guide

### By Algorithm Type

| Looking For | File Location |
|------------|---------------|
| Sorting Algorithms | `week_5_6/day_29_31_sorting_algorithms.py` |
| Searching Algorithms | `week_5_6/day_32_34_searching_algorithms.py` |
| Graph Algorithms | `week_7_8/day_46_48_graph_algorithms.py` |
| Tree Operations | `week_5_6/day_41_42_tree_basics.py` |
| Dynamic Programming | `week_9_10/day_57_59_dynamic_programming_basics.py` |
| Hash Tables | `week_5_6/day_38_40_hash_tables.py` |
| String Algorithms | `week_5_6/day_35_37_string_algorithms.py` |
| Greedy Algorithms | `week_11_12/day_71_73_greedy_algorithms.py` |
| Backtracking | `week_11_12/day_74_76_backtracking.py` |

### By Data Structure

| Data Structure | File Location |
|----------------|---------------|
| Arrays & Lists | `week_1_2/day_1_3_python_basics.py` |
| Stack & Queue | `week_1_2/day_10_12_oop_dsa.py` |
| Linked List | `week_1_2/day_10_12_oop_dsa.py` |
| Binary Tree | `week_5_6/day_41_42_tree_basics.py` |
| BST | `week_5_6/day_41_42_tree_basics.py` |
| AVL Tree | `week_7_8/day_43_45_advanced_trees.py` |
| Trie | `week_7_8/day_43_45_advanced_trees.py` |
| Heap | `week_7_8/day_43_45_advanced_trees.py` |
| Graph | `week_7_8/day_46_48_graph_algorithms.py` |
| Hash Table | `week_5_6/day_38_40_hash_tables.py` |

### By Problem Type

| Problem Type | File Location |
|--------------|---------------|
| Sorting Problems | `week_5_6/day_29_31_sorting_algorithms.py` |
| Searching Problems | `week_5_6/day_32_34_searching_algorithms.py` |
| String Matching | `week_5_6/day_35_37_string_algorithms.py` |
| DP Problems | `week_9_10/day_57_59_dynamic_programming_basics.py` |
| Greedy Problems | `week_11_12/day_71_73_greedy_algorithms.py` |
| Backtracking Problems | `week_11_12/day_74_76_backtracking.py` |
| Graph Problems | `week_7_8/day_46_48_graph_algorithms.py` |

---

## 🛠️ Troubleshooting

### Problem: "Python not found"
**Solution:**
```bash
# Use python3 instead of python
python3 week_1_2/day_1_3_python_basics.py

# Or check Python installation
which python
# or
where python  # Windows
```

### Problem: "Module not found"
**Solution:**
- Most code uses only built-in libraries
- If error occurs, check Python version (3.7+)
- No external packages required

### Problem: "File encoding error"
**Solution:**
```bash
# Ensure files are saved as UTF-8
# Most editors do this automatically
```

### Problem: "Import errors"
**Solution:**
- All imports are standard library
- If issues persist, verify Python installation
- Reinstall Python if necessary

---

## 📚 Additional Resources

### Recommended Study Approach

1. **Read the code** - Understand algorithm logic
2. **Run the code** - See it in action
3. **Modify the code** - Try different inputs
4. **Solve similar problems** - Apply what you learned
5. **Review complexity** - Understand time/space trade-offs

### Practice Tips

- ✅ **Code every day** - Consistency is key
- ✅ **Modify examples** - Experiment with code
- ✅ **Solve problems** - Apply on platforms like LeetCode
- ✅ **Review weekly** - Consolidate learning
- ✅ **Build projects** - Use algorithms in real projects

---

## 🤝 Contributing

If you want to improve this repository:

1. **Add more examples** - More test cases
2. **Optimize solutions** - Better implementations
3. **Fix bugs** - Report or fix issues
4. **Add comments** - Improve explanations
5. **Add problems** - More practice questions

---

## 📝 License

This repository is for educational purposes. Feel free to use, modify, and share!

---

## 🎯 Success Checklist

Track your progress:

- [ ] Week 1-2: Python fundamentals mastered
- [ ] Week 3-4: Math concepts understood
- [ ] Week 5-6: Core algorithms implemented
- [ ] Week 7-8: Advanced structures learned
- [ ] Week 9-10: DP patterns mastered
- [ ] Week 11-12: Problem-solving techniques applied
- [ ] Week 13-14: Advanced topics explored
- [ ] Week 15: Capstone projects completed

---

## 🚀 Quick Start Command

```bash
# Test everything works
python week_1_2/day_1_3_python_basics.py

# If successful, start your learning journey!
```

---

## 📞 Support

For questions or issues:
- Check code comments for explanations
- Review example outputs
- Modify test cases to understand better
- Practice on coding platforms

---

**Happy Learning! 🎓💻**

*Remember: Consistency beats intensity. Code a little every day, and you'll master DSA in no time!*

---

**Last Updated:** November 2024  
**Python Version Required:** 3.7+  
**Total Files:** 22 Python files  
**Total Days Covered:** 100 days of DSA learning
