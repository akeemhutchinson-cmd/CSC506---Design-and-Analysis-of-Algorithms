import time
from stack import Stack
from queue_ds import Queue
from dequeue_ds import Deque
from linked_list import LinkedList


def time_stack(n):
    """Push n cards, then pop n cards."""
    pile = Stack()
    start = time.perf_counter()

    for i in range(n):
        pile.push(i)

    for i in range(n):
        pile.pop()

    return time.perf_counter() - start


def time_queue(n):
    """Enqueue n cards, then dequeue n cards."""
    line = Queue()
    start = time.perf_counter()

    for i in range(n):
        line.enqueue(i)

    for i in range(n):
        line.dequeue()

    return time.perf_counter() - start


def time_deque(n):
    """Add n cards at the front, then remove n cards from the front."""
    box = Deque()
    start = time.perf_counter()

    for i in range(n):
        box.addFront(i)

    for i in range(n):
        box.removeFront()

    return time.perf_counter() - start


def time_linked_list(n):
    """Insert n cards at the end, then search for the last card."""
    binder = LinkedList()
    start = time.perf_counter()

    for i in range(n):
        binder.insert(i)

    binder.search(n - 1)

    return time.perf_counter() - start


if __name__ == "__main__":
    sizes = [1000, 5000, 10000]
    print("Cards Stack Queue Deque LinkedList")
    for n in sizes:
        a = time_stack(n)
        b = time_queue(n)
        c = time_deque(n)
        d = time_linked_list(n)
        print(f"{n:<7} {a:<9.5f} {b:<9.5f} {c:<9.5f} {d:<9.5f}")