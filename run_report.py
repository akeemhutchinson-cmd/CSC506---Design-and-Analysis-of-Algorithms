import csv

from sort_timing import run_tests

SIZES = [1000, 5000, 10000, 50000]

def save_csv(results, filename="results.csv"):
    """Save every result row to a CSV file."""
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Size", "Dataset", "Algorithm", "Seconds"])
        for size, data_type, algo_name, seconds in results:
            writer.writerow([size, data_type, algo_name, f"{seconds:.6f}"])

            
def print_best(results):
    """Print the fastest algorithm for each size and dataset type."""
    best = {}
    for size, data_type, algo_name, seconds in results:
        key = (size, data_type)
        if key not in best or seconds < best[key][1]:
            best[key] = (algo_name, seconds)

    for (size, data_type), (algo_name, seconds) in best.items():
        print(f"{size:>6} {data_type:<16} {algo_name:<9} {seconds:.6f}")


if __name__ == "__main__":
    all_results = run_tests(SIZES)
    save_csv(all_results)
    print_best(all_results)
    print("\nSaved results.csv")
            