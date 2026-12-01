# A hash table uses the key's hash to pick a bucket

The learner can explain that a hash function turns a key into a number, and the number picks a bucket in an array, so a lookup goes straight to one bucket instead of searching the whole array.
They also know that equal keys must give the same hash, which is why a dict key must not change after it is stored.

**Implications:** Collisions have not come up yet, so the lesson can start from what happens when two keys pick the same bucket.
