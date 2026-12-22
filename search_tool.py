import importlib.util
import random
import time
from pathlib import Path

def load_search_function(module_name):
    """Load a search function from the script's directory."""
    module_path = Path(__file__).resolve().with_name(f"{module_name}.py")
    spec = importlib.util.spec_from_file_location(module_name, module_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module {module_name} at {module_path}")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, module_name)

linear_search = load_search_function("linear_search")
binary_search = load_search_function("binary_search")

def time_once(search_function, items, target):
    """Run one search and return its result and the seconds it took."""
    start = time.perf_counter()
    result = search_function(items, target)
    end = time.perf_counter()
    return result, end - start

def main():
    print("Pokemon Card Search Tool: Linear v Binary Search")
    while True:
        choice = input("Pick a size (100,1000,10000) or 'q' to quit: ")
        if choice == 'q':
            break
        if choice not in ['100', '1000', '10000']:
            print("Invalid choice. Please pick 100, 1000, or 10000.")
            continue

        size = int(choice)
        binder = list(range(size))  # cards sorted for binary search
        shoebox = binder[:]  # copy of the same cards
        random.shuffle(shoebox)  # shuffled cards

        value = input(f"Type a card number to find (0 to {size-1}): ")
        if not value.lstrip('-').isdigit():
            print("Invalid. Please enter a whole number.")
            continue
        target = int(value)

        pos_linear, time_linear = time_once(linear_search, shoebox, target)
        pos_binary, time_binary = time_once(binary_search, binder, target)

        print(f"Linear Search: Position {pos_linear}, Time {time_linear:.8f} sec")
        print(f"Binary Search: Position {pos_binary}, Time {time_binary:.8f} sec")
        print()


main()
while True:
    choice = input("Pick a size (100,1000,10000) or 'q' to quit: ")
    if choice == 'q':
        break
    if choice not in ['100', '1000', '10000']:
        print("Invalid choice. Please pick 100, 1000, or 10000.")
        continue

    size = int(choice)
    binder = list(range(size))  # cards sorted for binary search
    shoebox = binder[:]  # copy of the same cards
    random.shuffle(shoebox)  # shuffled cards

    value = input(f"Type a card number to find (0 to {size-1}): ")
    if not value.lstrip('-').isdigit():
        print("Invalid. Please enter a whole number.")
        continue
    target = int(value)

    pos_linear, time_linear = time_once(linear_search, shoebox, target)
    pos_binary, time_binary = time_once(binary_search, binder, target)

    print(f"Linear Search: Position {pos_linear}, Time {time_linear:.8f} sec")
    print(f"Binary Search: Position {pos_binary}, Time {time_binary:.8f} sec")
    print

main()