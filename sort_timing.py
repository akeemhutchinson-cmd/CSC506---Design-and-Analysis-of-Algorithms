import time

from bubble_sort import bubble_sort
from selection_sort import selection_sort
from insertion_sort import insertion_sort
from merge_sort import merge_sort
from data_generator import generate_all

ALGORITHMS = {
    "Bubble": bubble_sort,
    "Selection": selection_sort,
    "Insertion": insertion_sort,
    "Merge": merge_sort,
}


def time_sort(sort_function, data):
    """Sort a copy of the data once and return the seconds it took."""
    start = time.perf_counter()
    result = sort_function(data)
    end = time.perf_counter()
    if result != sorted(data):
        raise ValueError("Sort returned the wrong order")
    return end - start


def run_tests(sizes):
    """Time every algorithm on every dataset type at every size. Return a list of result rows."""
    results = []
    for size in sizes:
        datasets = generate_all(size)
        for data_type, data in datasets.items():
            for algo_name, algo_function in ALGORITHMS.items():
                seconds = time_sort(algo_function, data)
                results.append((size, data_type, algo_name, seconds))
                print(f"{size:>6} {data_type:<16} {algo_name:<9} {seconds:.6f}")
    return results

# test that runs when you run this file directly
if __name__ == "__main__":
    run_tests([100, 500])            