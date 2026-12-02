# Notes

## What the learner knows
- Python dicts and sets, arrays, linked lists and basic Big-O.
- How a hash table stores and finds a key: the hash picks a bucket in an array, and equal keys give the same hash (quiz 0001).

## What the learner does not know yet
- Collisions, and how chaining or linear probing handles them.
- Load factor, resizing, and why a lookup can be slower than O(1).
- Tends to treat a matching hash as proof of a matching key.

## Working notes
- Asked for the full proof of the linear-probing unsuccessful-search cost, 1/2(1 + 1/(1-a)^2). Wants rigor, but has not yet learned collisions, load factor or linear probing. Offered a lesson that builds those first, then the proof.
