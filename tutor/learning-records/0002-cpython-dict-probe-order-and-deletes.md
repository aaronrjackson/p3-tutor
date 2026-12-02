# Can trace CPython's dict probe, order and delete rules

The learner traced the perturb probe sequence by hand with no error, explained insertion order from the append-only entries array, and explained why a delete frees no usable room, so the next insert resizes and rebuilds.
One gap remains: in the resize rule they counted the key being inserted (3 * 22 instead of 3 * 21), and they believed both counts give the same size, but 66 rounds up to 128, not 64.

**Evidence:** quiz 0001, submission s1: q1, q2, q4 and q5 correct with sound reasoning, q3 partial.

**Implications:** do not re-teach probing or the two-array layout. Use the resize count (keys present before the insert) as retrieval practice in the next lesson's warm-up. Sets and key-sharing dicts are within reach.
