def insertion_sort(items):
    """Sort a list from smallest to largest by sliding each card into place.
    Return a new sorted list and leave the original list unchanged."""
    data = items[:] # work on a copy
    for i in range(1, len(data)):
        current = data[i]
        j = i - 1
        while j >= 0 and data[j] > current:
            data[j + 1] = data[j] # shift the bigger card to the right
            j -= 1
        data[j + 1] = current # drop the card into its spot
    return data

#test
if __name__ == "__main__":
    print(insertion_sort([42, 7, 19, 3, 88, 56]))
    print(insertion_sort(["Wartortle", "Charizard", "Bulbasaur", "Eevee"]))
    print(insertion_sort([]))