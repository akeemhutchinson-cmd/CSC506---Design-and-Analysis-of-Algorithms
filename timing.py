import random
import time
import linear_search as linear_search_
import binary_search as binary_search_ # pyright: ignore[reportMissingImports]

def time_search(search_function, items, target, repeats=100):
    """Run one search multiple times and return the average seconds per search."""
    start = time.perf_counter()
    for _ in range(repeats):
        search_function(items, target)
    end = time.perf_counter()
    return (end - start) / repeats

if __name__ == "__main__":
    sizes = [100, 1000, 10000]
    missing_card = -1 # never appears in the list

    print("Size | Linear Search (s) | Binary Search (s)")
    for size in sizes:
        binder = list(range(size)) # cards sorted for binary search
        shoebox = binder[:] # copy of the same cards
        random.shuffle(shoebox) # shuffle cards for linear search

        linear_time = time_search(linear_search_.linear_search, shoebox, missing_card)
        binary_time = time_search(binary_search_.binary_search, binder, missing_card)

        print(f"{size:<6} | {linear_time:.8f} | {binary_time:.8f}")