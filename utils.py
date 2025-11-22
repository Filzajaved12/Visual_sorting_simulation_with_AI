# utils.py
import random
import csv
import os

# utils.py

def extract_features(arr):
    """
    Extract simple features from an array for AI model:
    - n: length of array
    - sortedness: fraction of elements in correct order
    - dup_frac: fraction of duplicate elements
    - val_range: max - min
    """
    n = len(arr)
    if n == 0:
        return {"n":0, "sortedness":0, "dup_frac":0, "val_range":0}

    # Sortedness
    sorted_count = sum(1 for i in range(n-1) if arr[i] <= arr[i+1])
    sortedness = sorted_count / (n-1) if n > 1 else 1

    # Duplicate fraction
    dup_frac = 1 - len(set(arr)) / n

    # Range
    val_range = max(arr) - min(arr)

    return {"n": n, "sortedness": sortedness, "dup_frac": dup_frac, "val_range": val_range}


def generate_random_array(size=10, min_val=1, max_val=100):
    """Generate a random array of given size"""
    return [random.randint(min_val, max_val) for _ in range(size)]

def save_steps_to_csv(data, filename='data/steps_dataset.csv'):
    """Save sorting steps/events to CSV"""
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['array', 'event', 'comparisons', 'swaps', 'total_ops'])
        for row in data:
            writer.writerow(row)

def is_sorted(arr):
    """Check if array is sorted"""
    return all(arr[i] <= arr[i+1] for i in range(len(arr)-1))

def flatten(arrays):
    """Flatten list of lists"""
    return [item for sublist in arrays for item in sublist]
