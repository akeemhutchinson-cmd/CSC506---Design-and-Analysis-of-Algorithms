class PriorityQueue:
    def __init__(self):
        """Start with an empty heap."""
        self.heap = []

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def _sift_up(self, i):
        """Move a new item up until its parent is bigger."""
        while i > 0:
            parent = (i - 1) // 2
            if self.heap[i][0] > self.heap[parent][0]:
                self._swap(i, parent)
                i = parent
            else:
                break

    def _sift_down(self, i):
        """Move an item down until both children are smaller."""
        size = len(self.heap)
        while True:
            left = 2 * i + 1
            right = 2 * i + 2
            largest = i
            if left < size and self.heap[left][0] > self.heap[largest][0]:
                largest = left
            if right < size and self.heap[right][0] > self.heap[largest][0]:
                largest = right
            if largest == i:
                break
            self._swap(i, largest)
            i = largest

    def insert(self, priority, item):
        """Add an item with a priority number."""
        self.heap.append([priority, item])
        self._sift_up(len(self.heap) - 1)

    def peek(self):
        """Look at the top item without removing it."""
        if len(self.heap) == 0:
            raise IndexError("Priority queue is empty.")
        return self.heap[0]

    def extract_max(self):
        """Remove and return the top item."""
        if len(self.heap) == 0:
            raise IndexError("Priority queue is empty.")
        top = self.heap[0]
        if len(self.heap) == 1:
            self.heap.pop()
        else:
            self.heap[0] = self.heap.pop()
            self._sift_down(0)
        return top

    def search(self, item):
        """Return True when the item is in the queue."""
        for pair in self.heap:
            if pair[1] == item:
                return True
        return False

    def delete(self, item):
        """Remove an item by name. Return True when found."""
        for i in range(len(self.heap)):
            if self.heap[i][1] == item:
                if i == len(self.heap) - 1:
                    self.heap.pop()
                else:
                    self.heap[i] = self.heap.pop()
                    parent = (i - 1) // 2
                    if i > 0 and self.heap[i][0] > self.heap[parent][0]:
                        self._sift_up(i)
                    else:
                        self._sift_down(i)
                return True
        return False

    def is_empty(self):
        return len(self.heap) == 0

    def size(self):
        return len(self.heap)


# Test
if __name__ == "__main__":
    line = PriorityQueue()
    line.insert(60, "Eevee")
    line.insert(150, "Charizard")
    line.insert(80, "Wartortle")
    line.insert(100, "Mew")
    print("Peek:", line.peek())
    print("Extract:", line.extract_max())
    print("Extract:", line.extract_max())
    print("Search Eevee:", line.search("Eevee"))
    print("Delete Eevee:", line.delete("Eevee"))
    print("Size:", line.size())
