# Notes

## What the learner knows
- Python dicts and sets, arrays, linked lists and basic Big-O.
- How a hash table stores and finds a key: the hash picks a bucket in an array, and equal keys give the same hash (quiz 0001).

## Working notes
- Lesson 0001 (30 min, O2) and quiz 0002 written; not yet taken. Open items: M1 (a lookup reads one slot, constant time) and M2 (a matching hash proves a matching key) are both addressed in the lesson.
- Next: load factor, resizing, CPython's dict probing (verify against dictobject.c).

## What the learner does not know yet
- Collisions, and how chaining or linear probing handles them.
- Load factor, resizing, and why a lookup can be slower than O(1).
- Tends to treat a matching hash as proof of a matching key.
