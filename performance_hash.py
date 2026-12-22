import time

from hash_table import HashTable


def linear_search(data, key):
    """Flip through every pair until the key shows up."""
    for pair in data:
        if pair[0] == key:
            return pair[1]
    return None


def run_test(n):
    """Build n cards, then time about 100 searches in each structure."""
    data = []
    table = HashTable(n // 4 + 1)
    for i in range(n):
        key = "Card" + str(i)
        data.append([key, i * 10])
        table.insert(key, i * 10)

    step = max(1, n // 100)
    targets = []
    for i in range(0, n, step):
        targets.append("Card" + str(i))

    start = time.perf_counter()
    for key in targets:
        table.search(key)
    hash_time = time.perf_counter() - start

    start = time.perf_counter()
    for key in targets:
        linear_search(data, key)
    linear_time = time.perf_counter() - start

    return len(targets), hash_time, linear_time


if __name__ == "__main__":
    print("Cards Searches Hash (sec) Linear (sec) Speedup")
    for n in [100, 1000, 5000, 10000]:
        searches, h, l = run_test(n)
        speedup = l / h if h else float("inf")
        print(f"{n:<7} {searches:<9} {h:<11.6f} {l:<13.6f} {speedup:.1f}x")
