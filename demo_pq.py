import priority_queue

line = priority_queue.PriorityQueue()

print("--- Inserting cards ---")
cards = [["Eevee", 60], ["Charizard", 150], ["Pikachu", 90],
 ["Mew", 100], ["Wartortle", 80]]
for card in cards:
 line.insert(card[1], card[0])
 print("Inserted", card[0], "with priority", card[1])

print("--- Peek at the top ---")
print("Top card:", line.peek())

print("--- Extract-max, one card at a time ---")
while line.size() > 0:
 top = line.extract_max()
 print("Extracted", top[1], "with priority", top[0])

print("Cards left in the line:", line.size())