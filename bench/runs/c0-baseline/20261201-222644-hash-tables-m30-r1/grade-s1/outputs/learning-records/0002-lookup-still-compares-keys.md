# Misconception to work on: a lookup is one fixed slot read (M1)

On quiz 0001 the learner chose "reads one fixed slot, same time however full" over "hash picks a bucket, then compare keys". They can compute a bucket (29 % 8 = 5) and explain why equal keys need equal hashes, but they skip the key comparison inside the bucket.
The next lesson should start from two different keys that share a bucket.

**Evidence:** quiz 0001, submission s1, items q1 (wrong, M1), q2 and q3 (correct).
