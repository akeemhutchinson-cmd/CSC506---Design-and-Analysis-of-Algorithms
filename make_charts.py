import csv
import os

import matplotlib
matplotlib.use("Agg")  # save PNG files without opening a window
import matplotlib.pyplot as plt


# The folder that holds this script
FOLDER = os.path.dirname(os.path.abspath(__file__))

DATASETS = ["random", "sorted", "reverse_sorted", "partially_sorted"]
ALGORITHMS = ["Bubble", "Selection", "Insertion", "Merge"]

def clean(name):
    """Turn 'Reverse Sorted' or 'reverse_sorted into 'reverse_sorted'."""
    return name.strip().lower().replace(" ", "_")

def load_results(filename= "results.csv"):
    """Read results.csv and return rows as (size, dataset, algorithm, seconds)."""
    path = os.path.join(FOLDER, filename)
    rows = []
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            lowered = {key.strip().lower(): value for key, value in row.items()}
            rows.append((
                int(lowered["size"]),
                clean(lowered["dataset"]),
                clean(lowered["algorithm"]),
                float(lowered["seconds"])
            ))
            print(f"Loaded {len(rows)} rows from {filename}")
    return rows

def make_chart(rows, dataset):
    """Draw one line chart for a dataset type and save it as a PNG."""
    plt.figure(figsize=(8, 5))
    has_data = False


    for algorithm in ALGORITHMS:
        points = []
        for size, data_type, algo_name, seconds in rows:
            if data_type == dataset and algo_name == clean(algorithm):
                points.append((size, max(seconds, 0.000001)))
        if points:
            points.sort()
            has_data = True
            sizes = [point[0] for point in points]
            times = [point[1] for point in points]
            plt.plot(sizes, times, marker="o", label=algorithm)

    if not has_data:
        print("No rows found for", dataset)
        plt.close()
        return

    title = dataset.replace("_", " ").title()
    plt.title("Sorting Time on " + title + " Data")
    plt.xlabel("Number of cards")
    plt.ylabel("Time (seconds)")
    plt.yscale("log")
    plt.legend()
    plt.grid(True)

    filename = "chart_" + dataset + ".png"
    plt.savefig(os.path.join(FOLDER, filename), dpi=150)
    print("Saved", filename)

if __name__ == "__main__":
    all_rows = load_results()
    for dataset in DATASETS:
        make_chart(all_rows, dataset)