from stack import Stack
from queue_ds import Queue
from dequeue_ds import Deque
from linked_list import LinkedList


class Box:
    """A concrete double-ended queue for this demonstration."""

    def __init__(self):
        self._items = []

    def addRear(self, value):
        self._items.append(value)

    def addFront(self, value):
        self._items.insert(0, value)

    def removeRear(self):
        if self.isEmpty():
            raise IndexError("removeRear from empty deque")
        return self._items.pop()

    def removeFront(self):
        if self.isEmpty():
            raise IndexError("removeFront from empty deque")
        return self._items.pop(0)

    def isEmpty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


print("--- Stack (LIFO) ---")
cards = Stack()
cards.push("Charizard")
cards.push("Eevee")
cards.push("Wartortle")
print(cards.pop())
print(cards.peek())

print("--- Queue (FIFO) ---")
line = Queue()
line.enqueue("Charizard")
line.enqueue("Eevee")
line.enqueue("Wartortle")
print(line.dequeue())
print(line.front())

print("--- Deque (both ends) ---")
box = Deque()
box.addRear("Eevee")
box.addFront("Charizard")
box.addRear("Wartortle")
print(box.removeFront())
print(box.removeRear())

print("--- LinkedList (chain) ---")


class Binder(LinkedList):
    """A concrete linked-list implementation for the binder example."""

    class _Node:
        def __init__(self, value):
            self.value = value
            self.next = None

    def __init__(self):
        self.head = None

    def insert(self, value):
        new_node = self._Node(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node

    def delete(self, value):
        current = self.head
        previous = None

        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                return True
            previous = current
            current = current.next

        return False

    def display(self):
        values = []
        current = self.head
        while current is not None:
            values.append(str(current.value))
            current = current.next
        print(" -> ".join(values) if values else "Empty")


binder = Binder()
binder.insert("Charizard")
binder.insert("Eevee")
binder.insert("Wartortle")
binder.display()
binder.delete("Eevee")