def linear_search(items, target):
    """Check each item from left to right. Return the position of the target, or -1 if target is missing."""
    for index in range(len(items)):
        if items[index] == target:
            return index
    return -1

# test
if __name__ == "__main__":
    cards = ["Charizard", "Bulbasaur", "Wartortle", "Gengar", "Onyx", "Gyarados"]
    print(linear_search(cards, "Wartortle"))  # expect 2
    print(linear_search(cards, "Diglett"))  # expect -1
    numbers = [42, 7, 19, 3, 88, 66]
    print(linear_search(numbers, 19))  # expect 2