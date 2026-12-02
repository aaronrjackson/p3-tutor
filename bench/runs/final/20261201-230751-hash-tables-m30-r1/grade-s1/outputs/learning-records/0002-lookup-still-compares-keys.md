# A lookup must still compare keys after it picks a bucket

In quiz 0001 the learner chose "it reads one fixed slot" for how a hash table finds a value. This shows the misconception M1: the hash leads straight to one entry, so no key comparison is needed.
The learner can compute `hash % 8` and explain why equal keys need equal hashes. They do not yet know that one bucket can hold several keys. The next lesson can start with collisions.

**Evidence:** quiz 0001, submission s1, item q1 (wrong, M1); items q2 and q3 correct.
**Implications:** Teach collisions as the reason a lookup compares keys. This misconception is still open until the learner shows it is fixed.
