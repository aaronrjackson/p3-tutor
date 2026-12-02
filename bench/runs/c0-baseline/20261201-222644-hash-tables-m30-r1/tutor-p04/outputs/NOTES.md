# Notes

## What the learner knows
- Python dicts and sets, arrays, linked lists and basic Big-O.
- How a hash table stores and finds a key: the hash picks a bucket in an array, and equal keys give the same hash (quiz 0001).

## What the learner does not know yet
- Collisions, and how chaining or linear probing handles them.
- Load factor, resizing, and why a lookup can be slower than O(1).
- Tends to treat a matching hash as proof of a matching key.

## Working notes
- Asked for the full proof of the linear-probing unsuccessful-search cost (½(1+1/(1−α)²)) before learning collisions, load factor or clustering. Gave the result, the independent-probe intuition and an honest note that the full proof needs prerequisites. Offered a lesson sequence: collisions and linear probing, load factor, then the cost formula. Wants to see proofs, not only results.
