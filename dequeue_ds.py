class Deque:
    """A double-ended queue built on a python list.
    The start of the list is the front and the end of the list is the rear."""

    def __init__(self):
        """Create an empty deque."""
        self._items = []

    def addFront(self, item):
        """Add an item to the front."""
        self._items.insert(0, item)

    def addRear(self, item):
        """Add an item to the rear."""
        self._items.append(item)

    def removeFront(self):
        """Remove and return the front item."""
        if self.isEmpty():
            raise IndexError("remove_front from empty deque")
        return self._items.pop(0)

    def removeRear(self):
        """Remove and return the rear item."""
        if self.isEmpty():
            raise IndexError("remove_rear from empty deque")
        return self._items.pop()

    def isEmpty(self):
        """Return True when the deque holds no items."""
        return len(self._items) == 0

    def size(self):
        """Return how many items the deque holds."""
        return len(self._items)


if __name__ == "__main__":
    box = Deque()
    print(box.isEmpty())
    box.addRear("Eevee")
    box.addRear("Wartortle")
    box.addFront("Charizard")
    print(box.removeFront())
    print(box.removeRear())
    print(box.size())
    print(box.isEmpty())