# test_algorithms.py
from algorithms.bubble_sort import bubble_sort
from algorithms.insertion_sort import insertion_sort
from algorithms.selection_sort import selection_sort
from algorithms.merge_sort import merge_sort
from algorithms.quick_sort import quick_sort
from algorithms.heap_sort import heap_sort

ALGS = {
    "bubble": bubble_sort,
    "insertion": insertion_sort,
    "selection": selection_sort,
    "merge": merge_sort,
    "quick": quick_sort,
    "heap": heap_sort
}

test_arr = [5, 3, 8, 1]

for name, func in ALGS.items():
    print(f"\n--- Testing {name.upper()} ---")
    try:
        frames, events, stats = func(test_arr.copy())

        print("\nEvents:")
        for e in events:
            print(e)

        print("\nFinal array:", frames[-1] if frames else "No frames")
        print("Stats:", stats)

    except Exception as e:
        print("ERROR:", e)
