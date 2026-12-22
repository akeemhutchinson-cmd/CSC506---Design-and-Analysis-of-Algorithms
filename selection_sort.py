def selection_sort(items):
    """Sort a list from smallest to largest by repeatedly picking the smallest card.
    Return a new sorted list and leave the original list unchanged."""
    data = items[:] # work on a copy
    n = len(data)
    for i in range(n - 1):
        smallest = i
        for j in range(i + 1, n):
            if data[j] < data[smallest]:
                smallest = j
        data[i], data[smallest] = data[smallest], data[i]
    return data

#test
if __name__ == "__main__":
    print(selection_sort([42, 7, 19, 3, 88, 56]))
    print(selection_sort(["Wartortle", "Charizard", "Bulbasaur", "Eevee"]))
    print(selection_sort([]))