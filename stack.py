class Stack:
    """A stack that follows last in, first out (LIFO) order.
    The end of the Python list acts as the top of the stack."""

    def __init__(self):
        """Create an empty stack."""
        self._items = []

    def push(self, item):
        """Place an item on top of the stack."""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item."""
        if self.isEmpty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        """Return the top item and leave it on the stack."""
        if self.isEmpty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def isEmpty(self):
        """Return True if the stack is empty."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the stack."""
        return len(self._items)


if __name__ == "__main__":
    cards = Stack()
    print(cards.isEmpty())
    cards.push("Charizard")
    cards.push("Eevee")
    cards.push("Wartortle")
    print(cards.peek())
    print(cards.pop())
    print(cards.pop())
    print(cards.size())
    print(cards.isEmpty())  

