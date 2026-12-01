import time
import random

# Function A
"""Big O time complexity: O(1). Direct index lookup."""
def get_first(data):
    return data[0]


# Function B
"""Big O time complexity: O(n). Uses a single loop to iterate through data"""
def count_matches(data, target):
    count = 0
    for item in data:
        if item == target:
            count += 1
    return count


# Function C
"""Big O time complexity: O(n²). 
Uses a nested for loop to append data[i] and data[j] for each j iteration nested within i iteration."""
def all_pairs(data):
    pairs = []
    for i in range(len(data)):
        for j in range(len(data)):
            pairs.append((data[i], data[j]))
    return pairs


# Function D 
"""Big O time complexity: O(log n). Is a loop with halving to update count whenever n is greater than 1."""
def mystery(n):
    count = 0
    while n > 1:
        n = n // 2 
        count += 1
    return count


# Function E
"""Big O time complexity: O(n log n). sum() is O(n), sorted is O(n log n)and the index lookup is O(1); the sort dominates, so the whole function is O(n log n)."""
def process(data):
    total = sum(data)
    sorted_data = sorted(data) # the sorted() makes this function a linearithmic operation. O(n log n) 
    first = data[0] # the list lookup then makes the process(data) function a O(1) operation. 
    return total, sorted_data, first



# Write and Benchmark
def benchmark(func, data):
    """Time how long each function takes."""
    start = time.time()
    func(data)
    end = time.time()
    return end - start

sizes = [1000, 5000, 10000] 
print(f"{'n':>7} | {'Nested (n²)':>12} | {'Set lookup O(1)':>14}")
print("-"*60) 

for size in sizes:
    data = list(range(size))
    random.shuffle(data) 
    
    t1 = benchmark(all_pairs, data) 
    t2 = benchmark(get_first, data)
    
    print(f"n={size:>6} | {t1:>10.4f}s | {t2:12.4}s") 
    
    