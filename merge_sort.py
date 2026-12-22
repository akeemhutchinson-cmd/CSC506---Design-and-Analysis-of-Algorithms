def merge(left, right):
     """Combine two sorted lists into one sorted list."""
     result = []
     i = j = 0
     while i < len(left) and j < len(right):
         if left[i] <= right[j]:
             result.append(left[i])
             i += 1
         else:
             result.append(right[j])
             j += 1
     result.extend(left[i:]) # add any cards left over
     result.extend(right[j:])
     return result

def merge_sort(items):
    """Sort a list from smallest to largest by splitting and merging piles.
    Return a new sorted list and leave original list unchanged."""
    if len(items) <= 1:
        return items[:] # one card or noonw is already sorted
    middle = len(items) // 2
    left = merge_sort(items[:middle])
    right = merge_sort(items[middle:])
    return merge(left, right)

if __name__ == "__main__":
    print(merge_sort([42, 7, 19, 3, 88, 56]))
    print(merge_sort(["Wartortle", "Charizard", "Bulbasaur", "Eevee"]))
    print(merge_sort([]))