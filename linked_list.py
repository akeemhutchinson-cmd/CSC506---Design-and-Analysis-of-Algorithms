class Node:
	"""One card in the chain: it holds a value and a link to the next node."""

	def __init__(self, value):
		self.value = value
		self.link = None


class LinkedList:
	"""A singly linked list that remembers only its first node (the head)."""

	def __init__(self):
		self.head = None
		self._size = 0

	def insert(self, value):
		"""Add a new node at the end of the list."""
		new_node = Node(value)
		if self.head is None:
			self.head = new_node
		else:
			current = self.head
			while current.link is not None:
				current = current.link
			current.link = new_node
		self._size += 1

	def delete(self, value):
		"""Remove the first node holding value. Return True if removed."""
		current = self.head
		previous = None
		while current is not None:
			if current.value == value:
				if previous is None:
					self.head = current.link
				else:
					previous.link = current.link
				self._size -= 1
				return True
			previous = current
			current = current.link
		return False

	def search(self, value):
		"""Return True when a node holds value."""
		current = self.head
		while current is not None:
			if current.value == value:
				return True
			current = current.link
		return False

	def display(self):
		"""Print the chain from head to end."""
		parts = []
		current = self.head
		while current is not None:
			parts.append(str(current.value))
			current = current.link
		print(" -> ".join(parts + ["None"]))

	def size(self):
		"""Return how many nodes the list holds."""
		return self._size


if __name__ == "__main__":
	binder = LinkedList()
	binder.insert("Charizard")
	binder.insert("Eevee")
	binder.insert("Wartortle")
	print(binder.search("Eevee"))
	print(binder.delete("Eevee"))
	print(binder.search("Eevee"))
	print(binder.size())