class HashTable:
    def __init__(self, capacity=11):
        """Create a binder with one empty page (list) per bucket."""
        if capacity < 1:
            raise ValueError("Capacity must be at least 1.")
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self.count = 0

    def _hash(self, key):
        """Turn a key into a bucket number from 0 to capacity - 1."""
        total = 0
        for ch in str(key):
            total = total * 31 + ord(ch)
        return total % self.capacity

    def insert(self, key, value):
        """Add a key-value pair. Update the value when the key already exists."""
        if key is None:
            raise ValueError("Key cannot be None.")
        bucket = self.buckets[self._hash(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self.count += 1

    def search(self, key):
        """Return the value for a key, or None when the key is missing."""
        bucket = self.buckets[self._hash(key)]
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return None

    def delete(self, key):
        """Remove a key. Return True when it was found, False otherwise."""
        bucket = self.buckets[self._hash(key)]
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket.pop(i)
                self.count -= 1
                return True
        return False

    def length(self):
        """Return how many key-value pairs the table holds."""
        return self.count

    def display(self):
        """Print every bucket so you can see the chains."""
        for i in range(self.capacity):
            print("Bucket", i, ":", self.buckets[i])


# Test
if __name__ == "__main__":
    binder = HashTable(5)
    binder.insert("Charizard", 150)
    binder.insert("Eevee", 60)
    binder.insert("Wartortle", 80)
    binder.insert("Pikachu", 90)
    binder.insert("Mew", 100)
    binder.insert("Snorlax", 120)
    binder.display()
    print("Eevee:", binder.search("Eevee"))
    print("Ditto:", binder.search("Ditto"))
    print("Delete Eevee:", binder.delete("Eevee"))
    print("Delete Eevee again:", binder.delete("Eevee"))
    print("Total cards:", binder.length())