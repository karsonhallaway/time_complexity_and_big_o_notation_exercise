# Function A
"""Big O time complexity: O(1). Set lookup."""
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
"""Big O time complexity: O(log n). Uses a binary search with a while loop to update count whenever n is greater than 1."""
def mystery(n):
    count = 0
    while n > 1:
        n = n 
        count += 1
    return count


# Function E
"""Big O time complexity: O(1) as the slowest time complexity. O(n log n) as the fastest time complexity."""
def process(data):
    total = sum(data)
    sorted_data = sorted(data) # the sorted() makes this function a logrithmic operation. O(n log n) 
    first = data[0] # the list lookup then makes the process(data) function a O(1) operation. 
    return total, sorted_data, first




# Write and Benchmark