Here is one general README that covers all three projects. Use it as the main README for a single portfolio repo, for example cs-algorithms-portfolio.

Pokémon Algorithms Portfolio

Three Python projects that use a Pokémon card shop to explain data structures and algorithms. Each project includes working code, tests, timing results, and a written analysis.

Built for CSC 506: Design and Analysis of Algorithms.

The Card Shop Picture

| Concept | Card shop version |
|---|---|
| Stack | A pile of cards. The last card placed on top comes off first. |
| Queue | A line at the shop. The first trainer in line gets served first. |
| Deque | A line where trainers join or leave at either end. |
| LinkedList | A chain of cards where each card points to the next one. |
| Hash table | A binder with drawers. The hash function picks the drawer for each card. |
| Priority queue | A checkout line where the highest-priority card (Charizard, 150) steps up first. |
| Sorting | Organizing a card collection from lowest to highest value. |

Projects

1. Linear Data Structures

Stack, Queue, Deque, and LinkedList classes with combined tests, problem-solving examples, and a two-page performance analysis.

Folder: linear-data-structures/

2. Sorting Algorithm Showdown

Bubble, Selection, Insertion, and Merge sort timed on random, sorted, reverse sorted, and partially sorted data at 1,000, 5,000, 10,000, and 50,000 items. Results export to CSV with four charts and a recommendation guide.

Folder: sorting-showdown/

3. Hash Table and Priority Queue

A hash table with separate chaining and a multiply-by-31 string hash, plus a binary max-heap priority queue. Both support insert, search, and delete, and both passed tests on 120 cards.

Folder: hash-table-priority-queue/

Key Results

Sorting at 50,000 random items: Merge sort finished in 0.083 seconds, and Bubble sort needed 76.487 seconds, about a 900x gap.

Hash search vs. linear search at 10,000 cards: Hash search took 0.000113 seconds, and linear search took 0.009558 seconds, an 84.4x speedup.

| Cards | Hash (sec) | Linear (sec) | Speedup |
|---|---|---|---|
| 100 | 0.000101 | 0.000243 | 2.4x |
| 1,000 | 0.000048 | 0.001095 | 22.7x |
| 5,000 | 0.000063 | 0.004716 | 74.7x |
| 10,000 | 0.000113 | 0.009558 | 84.4x |

Hash Function Snippet

`python
def _hash(self, key):
 total = 0
 for ch in str(key):
 total = total * 31 + ord(ch)
 return total % self.capacity
`

In a table of 11 buckets, "Card7" lands in bucket 2.

Repo Layout

`
cs-algorithms-portfolio/
├── README.md
├── linear-data-structures/
├── sorting-showdown/
├── hash-table-priority-queue/
│ ├── hash_table.py
│ ├── priority_queue.py
│ ├── test_hash_pq.py
│ ├── performance_hash.py
│ └── demo_pq.py
└── screenshots/
`

Run It

`
cd hash-table-priority-queue
python test_hash_pq.py
python demo_pq.py
python performance_hash.py
`

Replace the folder and file names with your own for the other two projects.

What I Learned

- Short hash chains keep search close to O(1) on average, and table size controls chain length.
- Merge sort holds up on every dataset type, and Insertion sort shines on nearly sorted data.
- Each data structure fits a different job, and clear tests make that visible.
- Debugging means reading the output and tracing each symptom to its cause. Pasted code lost its empty parentheses, Python printed the method itself, and typing them by hand fixed it.

Tools

Python 3, VS Code, Windows PowerShell, CSV export.

About Me

Sales operations professional building a software and analytics foundation, with green energy as my target industry. Next up: analyzing U.S. renewable energy data from EIA and NREL with Python and pandas.
``
