import http
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class Queue:
    def __init__(self):
        self.head = None # front of the line
        self.tail = None # back of the line
        self.size = 0

    def enqueue(self, value):
        new_node =  Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
            self.size += 1

    def dequeue(self):
        if self.head is None:
            return None
        removed = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return removed

    def search(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

line = Queue()
line.enqueue("Ava")
line.enqueue("Ben")
print(line.dequeue()) # Ava
print(line.search("Ben")) # True