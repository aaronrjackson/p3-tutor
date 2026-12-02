# Notes

## What the learner knows
- Python dicts and sets, arrays, linked lists and basic Big-O.
- How a hash table stores and finds a key: the hash picks a bucket in an array, and equal keys give the same hash (quiz 0001).

## What the learner does not know yet
- Collisions, and how chaining or linear probing handles them.
- Load factor, resizing, and why a lookup can be slower than O(1).
- Tends to treat a matching hash as proof of a matching key.
- Misconception shown: reads O(1) as "every lookup takes exactly the same time" (corrected in chat, record 0002). Not yet confirmed that the correction landed.

## Working notes
- Plans to use a dict with about 10 million items in their project; keep examples close to that (memory use, key type, cost of hashing).
- Offered a lesson on collisions, load factor and resizing.
