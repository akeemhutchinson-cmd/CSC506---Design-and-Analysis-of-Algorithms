def binary_search(items,target):
    """Search a SORTED list by cutting the search are in half eatch time. 
    Return the position of the target, or -1 if target is missing."""
    low = 0
    high = len(items) - 1

    while low <= high:
        middle = (low + high) // 2
        if items[middle] == target:
            return middle
        elif items[middle] < target:
            low = middle + 1
        else:
            high = middle - 1

    return -1

# test
if __name__ == "__main__":
    cards = ["Bulbasaur", "Charizard", "Gengar", "Gyarados", "Onyx", "Wartortle"]
    print(binary_search(cards, "Wartortle"))  # expect 5
    print(binary_search(cards, "Diglett"))  # expect -1
    numbers = [3, 7, 19, 42, 56, 88]
    print(binary_search(numbers, 19))  # expect 2