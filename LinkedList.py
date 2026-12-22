class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def add_to_front(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def add_to_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.size += 1

    def remove_first(self):
        if self.head is None:
            return None
        removed = self.head.value
        self.head = self.head.next
        self.size -= 1
        return removed

    def search(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False


items = LinkedList()
items.add_to_front("B")
items.add_to_front("A")
items.add_to_end("C")
print(items.search("C"))
print(items.remove_first())
print(items.size)
