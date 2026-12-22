import importlib.util
from pathlib import Path

from hash_table import HashTable

_priority_queue_path = Path(__file__).resolve().parent / "priority_queue.py"
_priority_queue_spec = importlib.util.spec_from_file_location("priority_queue", _priority_queue_path)
if _priority_queue_spec is None or _priority_queue_spec.loader is None:
    raise ImportError(f"Could not load priority queue module from {_priority_queue_path}")
_priority_queue_module = importlib.util.module_from_spec(_priority_queue_spec)
_priority_queue_spec.loader.exec_module(_priority_queue_module)
PriorityQueue = _priority_queue_module.PriorityQueue

TOTAL = 120

print("--- Hash Table test ---")
binder = HashTable(11)
for i in range(TOTAL):
    binder.insert("Card" + str(i), i * 10)
print("Inserted:", binder.length())

print("Search Card7:", binder.search("Card7"))
print("Search Card119:", binder.search("Card119"))
print("Search Ditto:", binder.search("Ditto"))

print("Delete Card7:", binder.delete("Card7"))
print("Delete Card7 again:", binder.delete("Card7"))
print("Search Card7 after delete:", binder.search("Card7"))
print("Count after delete:", binder.length())

print("--- Priority Queue test ---")
line = PriorityQueue()
for i in range(TOTAL):
    line.insert((i * 37) % 101, "Card" + str(i))
print("Inserted:", line.size())
print("Peek:", line.peek())

print("Search Card5:", line.search("Card5"))
print("Delete Card5:", line.delete("Card5"))
print("Search Card5 after delete:", line.search("Card5"))
print("Size after delete:", line.size())

previous = 1000
in_order = True
while not line.is_empty():
    top = line.extract_max()
    if top[0] > previous:
        in_order = False
    previous = top[0]
print("Extracted in descending order:", in_order)
print("Size at the end:", line.size())
