class Queue:
    """A queue that follows first in, first out (FIFO) order.
    The start of the python list is the front of the line."""

    def __init__(self):
        """Create an empty queue."""
        self._items = []

    def enqueue(self, item):
        """Add an item to the back of the line."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the item at the front."""
        if self.isEmpty():
            raise IndexError("dequeue from empty queue")
        return self._items.pop(0)

    def front(self):
        """Return the item at the front without removing it."""
        if self.isEmpty():
            raise IndexError("front from empty queue")
        return self._items[0]

    def isEmpty(self):
        """Return True if the queue holds no items."""
        return len(self._items) == 0

    def size(self):
        """Return how many items the queue holds."""
        return len(self._items)


# Test
if __name__ == "__main__":
    line = Queue()
    print(line.isEmpty())
    line.enqueue("Charizard")
    line.enqueue("Eevee")
    line.enqueue("Wartortle")
    print(line.front())
    print(line.dequeue())
    print(line.dequeue())
    print(line.size())
    print(line.isEmpty())