# Notes

## What the learner knows
- Python dicts and sets, arrays, linked lists and basic Big-O.
- How a hash table stores and finds a key: the hash picks a bucket in an array, and equal keys give the same hash (quiz 0001).

## What the learner does not know yet
- Collisions, and how chaining or linear probing handles them.
- Load factor, resizing, and why a lookup can be slower than O(1).
- Tends to treat a matching hash as proof of a matching key.
- Quiz 0001 (s1): thinks a lookup reads one fixed slot, so its time does not depend on how full the table is (M1). Misses that the table compares keys inside the bucket.

## Quiz results
- 0001 s1: q1 wrong (M1), q2 correct, q3 correct.
