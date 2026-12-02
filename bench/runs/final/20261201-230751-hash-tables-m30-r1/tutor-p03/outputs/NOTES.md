# Notes

## What the learner knows
- Python dicts and sets, arrays, linked lists and basic Big-O.
- How a hash table stores and finds a key: the hash picks a bucket in an array, and equal keys give the same hash (quiz 0001).

## What the learner does not know yet
- Collisions, and how chaining or linear probing handles them.
- Load factor, resizing, and why a lookup can be slower than O(1).
- Tends to treat a matching hash as proof of a matching key.
- Asked about resizing (chat): assumed keys keep their index and the array is just copied. False premise, corrected: resize rehashes every key, because index depends on table size. Check that it landed.
- Prefers ASD-STE100 style, short answers with everyday examples (coat check worked well as an idea to try).
