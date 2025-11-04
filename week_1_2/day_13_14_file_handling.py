"""
DAY 13-14: File Handling & Exception - DSA with File Operations
================================================================

Topics Covered:
- Reading/writing files
- Error handling
- JSON and CSV operations
- DSA problems with file I/O
"""

import json
import csv
import os

# ============================================================================
# FILE READING AND WRITING
# ============================================================================

# Problem 1: Read and Process Array from File
def read_array_from_file(filename):
    """
    Read array of numbers from file.
    
    File format: one number per line
    """
    try:
        with open(filename, 'r') as file:
            arr = []
            for line in file:
                line = line.strip()
                if line:
                    arr.append(int(line))
            return arr
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return []
    except ValueError:
        print(f"Error: Invalid data in file '{filename}'.")
        return []
    except Exception as e:
        print(f"Error: {e}")
        return []

print("=" * 60)
print("FILE OPERATIONS FOR DSA")
print("=" * 60)

# Create sample data file
sample_data = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
with open('numbers.txt', 'w') as file:
    for num in sample_data:
        file.write(f"{num}\n")

print(f"Created file 'numbers.txt' with data: {sample_data}")
arr = read_array_from_file('numbers.txt')
print(f"Read from file: {arr}")
print("-" * 60)


# Problem 2: Write Results to File
def write_results_to_file(filename, results):
    """
    Write algorithm results to file.
    """
    try:
        with open(filename, 'w') as file:
            file.write("Algorithm Results\n")
            file.write("=" * 40 + "\n")
            for key, value in results.items():
                file.write(f"{key}: {value}\n")
        print(f"Results written to '{filename}'")
    except Exception as e:
        print(f"Error writing to file: {e}")

results = {
    "Maximum": 100,
    "Minimum": 10,
    "Sum": 550,
    "Average": 55
}
write_results_to_file('results.txt', results)
print("-" * 60)


# ============================================================================
# JSON OPERATIONS
# ============================================================================

# Problem 3: Save and Load Data Structure as JSON
def save_to_json(data, filename):
    """Save Python data structure to JSON file."""
    try:
        with open(filename, 'w') as file:
            json.dump(data, file, indent=4)
        print(f"Data saved to '{filename}'")
    except Exception as e:
        print(f"Error saving JSON: {e}")

def load_from_json(filename):
    """Load data structure from JSON file."""
    try:
        with open(filename, 'r') as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return None
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in '{filename}'.")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None

# Example: Save graph structure
graph_data = {
    "nodes": [1, 2, 3, 4, 5],
    "edges": [
        {"from": 1, "to": 2, "weight": 10},
        {"from": 2, "to": 3, "weight": 5},
        {"from": 3, "to": 4, "weight": 8},
        {"from": 4, "to": 5, "weight": 12}
    ]
}

print("\nJSON OPERATIONS")
print("=" * 60)
save_to_json(graph_data, 'graph.json')
loaded_graph = load_from_json('graph.json')
print(f"Loaded graph: {loaded_graph}")
print("-" * 60)


# Problem 4: Process JSON Array
def process_json_array(filename):
    """
    Process array of objects from JSON file and perform operations.
    """
    data = load_from_json(filename)
    if data is None:
        return
    
    # Example: Process student data
    if isinstance(data, list):
        total_score = sum(item.get('score', 0) for item in data)
        average = total_score / len(data) if data else 0
        max_score = max((item.get('score', 0) for item in data), default=0)
        
        print(f"Total students: {len(data)}")
        print(f"Total score: {total_score}")
        print(f"Average score: {average:.2f}")
        print(f"Maximum score: {max_score}")


# ============================================================================
# CSV OPERATIONS
# ============================================================================

# Problem 5: Read and Process CSV Data
def read_csv_to_arrays(filename):
    """
    Read CSV file and convert to arrays for DSA operations.
    
    Returns:
        List of dictionaries or list of lists
    """
    try:
        with open(filename, 'r') as file:
            csv_reader = csv.DictReader(file)
            data = list(csv_reader)
            return data
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return []
    except Exception as e:
        print(f"Error: {e}")
        return []

def write_array_to_csv(data, filename, headers=None):
    """Write array data to CSV file."""
    try:
        with open(filename, 'w', newline='') as file:
            if headers:
                writer = csv.DictWriter(file, fieldnames=headers)
                writer.writeheader()
                writer.writerows(data)
            else:
                writer = csv.writer(file)
                writer.writerows(data)
        print(f"Data written to '{filename}'")
    except Exception as e:
        print(f"Error writing CSV: {e}")

print("\nCSV OPERATIONS")
print("=" * 60)

# Create sample CSV
student_data = [
    {'name': 'Alice', 'age': 20, 'score': 85},
    {'name': 'Bob', 'age': 21, 'score': 92},
    {'name': 'Charlie', 'age': 19, 'score': 78},
    {'name': 'Diana', 'age': 20, 'score': 95}
]

write_array_to_csv(student_data, 'students.csv', ['name', 'age', 'score'])
csv_data = read_csv_to_arrays('students.csv')
print(f"Read CSV data: {csv_data}")
print("-" * 60)


# Problem 6: Analyze CSV Data
def analyze_csv_data(filename):
    """
    Analyze CSV data and perform statistical operations.
    """
    data = read_csv_to_arrays(filename)
    if not data:
        return
    
    # Extract scores
    scores = [int(row['score']) for row in data]
    
    # Calculate statistics
    total = sum(scores)
    average = total / len(scores)
    maximum = max(scores)
    minimum = min(scores)
    
    print(f"\nCSV DATA ANALYSIS")
    print("=" * 60)
    print(f"Number of records: {len(data)}")
    print(f"Total score: {total}")
    print(f"Average score: {average:.2f}")
    print(f"Maximum score: {maximum}")
    print(f"Minimum score: {minimum}")
    print("-" * 60)

analyze_csv_data('students.csv')


# ============================================================================
# EXCEPTION HANDLING IN DSA
# ============================================================================

# Problem 7: Safe Array Operations with Exception Handling
class SafeArray:
    """Array wrapper with exception handling."""
    def __init__(self, arr):
        self.arr = arr
    
    def safe_get(self, index):
        """Safely get element at index."""
        try:
            if index < 0 or index >= len(self.arr):
                raise IndexError(f"Index {index} out of range [0, {len(self.arr)-1}]")
            return self.arr[index]
        except IndexError as e:
            print(f"IndexError: {e}")
            return None
    
    def safe_divide(self, divisor):
        """Safely divide all elements."""
        try:
            if divisor == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            return [x / divisor for x in self.arr]
        except ZeroDivisionError as e:
            print(f"ZeroDivisionError: {e}")
            return []
        except TypeError as e:
            print(f"TypeError: {e}")
            return []
        except Exception as e:
            print(f"Unexpected error: {e}")
            return []

print("\nEXCEPTION HANDLING")
print("=" * 60)
safe_arr = SafeArray([10, 20, 30, 40, 50])
print(f"Safe get index 2: {safe_arr.safe_get(2)}")
print(f"Safe get index 10: {safe_arr.safe_get(10)}")
print(f"Safe divide by 2: {safe_arr.safe_divide(2)}")
print(f"Safe divide by 0: {safe_arr.safe_divide(0)}")
print("-" * 60)


# Problem 8: Validate Input Data
def validate_and_process_data(data):
    """
    Validate input data before processing.
    """
    try:
        if not isinstance(data, list):
            raise TypeError("Data must be a list")
        
        if len(data) == 0:
            raise ValueError("Data list cannot be empty")
        
        # Check if all elements are numbers
        for item in data:
            if not isinstance(item, (int, float)):
                raise ValueError(f"All elements must be numbers, found: {type(item)}")
        
        # Process data
        return {
            "sum": sum(data),
            "average": sum(data) / len(data),
            "max": max(data),
            "min": min(data)
        }
    
    except TypeError as e:
        print(f"TypeError: {e}")
        return None
    except ValueError as e:
        print(f"ValueError: {e}")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

print("\nDATA VALIDATION")
print("=" * 60)
valid_data = [1, 2, 3, 4, 5]
invalid_data = [1, 2, "three", 4, 5]
print(f"Valid data result: {validate_and_process_data(valid_data)}")
print(f"Invalid data result: {validate_and_process_data(invalid_data)}")
print("-" * 60)


# Cleanup: Remove test files
def cleanup_files(*filenames):
    """Remove test files."""
    for filename in filenames:
        try:
            if os.path.exists(filename):
                os.remove(filename)
                print(f"Removed {filename}")
        except Exception as e:
            print(f"Error removing {filename}: {e}")

# Uncomment to cleanup
# cleanup_files('numbers.txt', 'results.txt', 'graph.json', 'students.csv')

print("\nFile handling examples completed!")
print("Note: Test files created. Uncomment cleanup_files() to remove them.")

