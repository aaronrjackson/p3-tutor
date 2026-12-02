# Notes

## What the learner knows
- Python dicts and sets, arrays, linked lists and basic Big-O.
- How a hash table stores and finds a key: the hash picks a bucket in an array, and equal keys give the same hash (quiz 0001).

## What the learner does not know yet
- Collisions, and how chaining or linear probing handles them.
- Load factor, resizing, and why a lookup can be slower than O(1).
- Asked (session 2) whether a resize keeps every key at the same index and just copies the array: false premise, corrected in chat (keys are rehashed into new positions). Check it landed.
- Tends to treat a matching hash as proof of a matching key.
