def bubble_sort(items):
    """Sort a list from smallest to largest by swapping neighbors.
    Return a new sorted list and leave the original list unchanged.
    """
    data = items[:]
    n = len(data)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        if not swapped: # no swaps means the list is already sorted
            break
    return data

#test
if __name__ == "__main__":
    print(bubble_sort([42, 7, 19, 3, 88, 56]))
    print(bubble_sort(["Wartortle", "Charizard", "Bulbasaur", "Eevee"]))
    print(bubble_sort([]))