# Notes

## What the learner knows
- Python dicts and sets, arrays, linked lists and basic Big-O.
- How a hash table stores and finds a key: the hash picks a bucket in an array, and equal keys give the same hash (quiz 0001).

## What the learner does not know yet
- Collisions, and how chaining or linear probing handles them.
- Load factor, resizing, and why a lookup can be slower than O(1).
- Tends to treat a matching hash as proof of a matching key.
- Open misconception M1 (quiz 0001, q1): thinks a lookup reads one fixed slot, so it skips the key comparison. One bucket can hold several keys.
- Next step given: write two different keys that go to bucket 5 with hash % 8, then say how a lookup tells them apart.
