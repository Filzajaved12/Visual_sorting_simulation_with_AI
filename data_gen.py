# data_gen.py
import csv
import random
from algorithms.bubble_sort import bubble_sort
from algorithms.insertion_sort import insertion_sort
from algorithms.selection_sort import selection_sort
from algorithms.merge_sort import merge_sort
from algorithms.quick_sort import quick_sort
from algorithms.heap_sort import heap_sort
import os

ALGORITHMS = {
    "bubble": bubble_sort,
    "insertion": insertion_sort,
    "selection": selection_sort,
    "merge": merge_sort,
    "quick": quick_sort,
    "heap": heap_sort
}

os.makedirs("data", exist_ok=True)

rows = []
NUM_SAMPLES = 400  # Adjust for speed/faster demo

for _ in range(NUM_SAMPLES):
    arr_len = random.randint(3, 10)
    arr = [random.randint(1, 20) for _ in range(arr_len)]
    
    for algo_name, func in ALGORITHMS.items():
        _, _, stats = func(arr.copy())
        total_ops = stats["total_ops"]
        rows.append([str(arr), algo_name, total_ops])

with open("data/steps_dataset.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["array", "algorithm", "total_ops"])
    writer.writerows(rows)

print(f"Dataset generated: {len(rows)} rows in data/steps_dataset.csv")
