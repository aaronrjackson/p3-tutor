# Notes

## What the learner knows
- Python dicts and sets, arrays, linked lists and basic Big-O.
- How a hash table stores and finds a key: the hash picks a bucket in an array, and equal keys give the same hash (quiz 0001).

## Working notes
- Lesson 0001 (objective O2, 30 min) covers collisions, chaining and linear probing. Quiz 0002 checks it. Nothing is shown yet about how the learner did.
- Next lesson: load factor, resizing, why a dict gets slow, deletion with probing, and how CPython's probe order differs.

## What the learner does not know yet
- Collisions, and how chaining or linear probing handles them.
- Load factor, resizing, and why a lookup can be slower than O(1).
- Tends to treat a matching hash as proof of a matching key.
