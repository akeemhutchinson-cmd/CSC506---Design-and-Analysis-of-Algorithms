import random

def random_data(size):
    """Return a shuffled list of the numbers 0 to size - 1."""
    data = list(range(size))
    random.shuffle(data)
    return data


def sorted_data(size):
    """Return a list already in order from smallest to largest."""
    return list(range(size))


def reverse_sorted_data(size):
    """Return a list in order from largest to smallest."""
    return list(range(size - 1, -1, -1))


def partially_sorted_data(size, shuffle_fraction=0.1):
    """Return a mostly sorted list with a small share of cards swapped around."""
    data = list(range(size))
    swaps = int(size * shuffle_fraction)
    for _ in range(swaps):
        a = random.randrange(size)
        b = random.randrange(size)
        data[a], data[b] = data[b], data[a]
    return data


def generate_all(size):
    """Return all four dataset types in a dictionary."""
    return {
        "random": random_data(size),
        "sorted": sorted_data(size),
        "reverse_sorted": reverse_sorted_data(size),
        "partially_sorted": partially_sorted_data(size)
    }


#test
if __name__ == "__main__":
    for name, data in generate_all(10).items():
        print(f"{name}: {data}")