import time
import random

# Function A
def get_first(data):
    """Big O time complexity: O(1). Direct index lookup."""
    return data[0]


# Function B
def count_matches(data, target):
    """Big O time complexity: O(n). Uses a single loop to iterate through data"""
    count = 0
    for item in data:
        if item == target:
            count += 1
    return count


# Function C
def all_pairs(data):
    """Big O time complexity: O(n²). 
    Uses a nested for loop to append data[i] and data[j] for each j iteration nested within i iteration."""
    pairs = []
    for i in range(len(data)):
        for j in range(len(data)):
            pairs.append((data[i], data[j]))
    return pairs


# Function D 
def mystery(n):
    """Big O time complexity: O(log n). Is a loop with halving to update count whenever n is greater than 1."""
    count = 0
    while n > 1:
        n = n // 2 
        count += 1
    return count


# Function E
def process(data):
    """Big O time complexity: O(n log n). sum() is O(n), sorted is O(n log n)and the index lookup is O(1); the sort dominates, so the whole function is O(n log n)."""
    total = sum(data)
    sorted_data = sorted(data) # the sorted() makes this function a linearithmic operation. O(n log n) 
    first = data[0] # the list lookup then makes the process(data) function a O(1) operation. 
    return total, sorted_data, first

def count_pairs_slow(data, target):
    """Function 1: nested loops, O(n²)"""
    count = 0
    for i in range(len(data)):
        for j in range(i+1, len(data)):
            if data[i] + data[j] == target:
                count += 1
    return count

def count_pairs_fast(data, target):
    """Function 2: set or dictionary O(n)"""
    count = 0
    seen = {}
    for x in data:
        partner = target - x
        if partner in seen:
            count += seen[partner]
        seen[x] = seen.get(x, 0) + 1
    return count
            



# Write and Benchmark
def benchmark(func, data, target):
    """Time how long each function takes."""
    start = time.perf_counter()
    func(data, target)
    end = time.perf_counter()
    return end - start

test = [1, 2, 3, 4, 5, 3]
print(count_pairs_slow(test, 6))
print(count_pairs_fast(test, 6)) 

sizes = [1000, 5000, 10000] 
print(f"{'n':>7} | {'Nested (n²)':>12} | {'Set/dict O(n)':>14}")
print("-"*45) 

for size in sizes:
    data = list(range(size))
    random.shuffle(data) 
    
    assert count_pairs_slow(data, target=size) == count_pairs_fast(data, target=size), f"Mismatch at n={size}" # checking if they return the same count.
    
    t1 = benchmark(count_pairs_slow, data, target=size)
    t2 = benchmark(count_pairs_fast, data, target=size)
    
    print(f"n={size:>6} | {t1:>10.4f}s | {t2:12.4f}s") 
    
    
    