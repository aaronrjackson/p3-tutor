# Notes

## What the learner knows

- Hash table basics: a hash picks a bucket, equal keys need equal hashes, separate chaining and linear probing, O(1) average and O(n) worst case lookups. See `learning-records/0001-hash-table-basics-known.md`.
- Big-O and basic data structures.
- CPython dict: can trace the perturb probe, explain insertion order from the entries array, and explain that deletes free no usable room (quiz 0001). See `learning-records/0002-cpython-dict-probe-order-and-deletes.md`.
- Open gap: the resize rule counts the keys present before the insert (3 * used), not used + 1.
- Has never read CPython source.

## Objectives

- O1: explain how CPython's dict works under the hood: open addressing with the perturb probe sequence, the compact layout that keeps insertion order, when a dict resizes, and why str and bytes hashes are randomized. Lesson `lessons/0001-how-cpython-dict-works.html`, quiz `quizzes/0001.json` (not taken yet), cheat sheet `cheatsheets/cpython-dict.html`.

## Misconception ids

- M1: CPython's dict uses separate chaining (a list per bucket).
- M2: on a collision, CPython probes the next slot (plain linear probing).
- M3: deleting a key frees its capacity at once, or makes the dict shrink.
- M4: dict order follows the hash or the slot position, not insertion.
- M5: hash randomization keeps the hashed data secret, rather than stopping hash-flooding attacks.

## Working notes

- 2026-12-01: asked for a 15-minute lesson on CPython dict internals.
- 2026-12-01: mission is mostly curiosity: stop treating dicts as magic, with performance in later projects as a bonus. Written to `MISSION.md`. Good next topics: sets (same table, no entries array), key-sharing dicts for instance attributes, memory use of dicts versus `__slots__`.
- 2026-12-01: read lesson 0001 and took quiz 0001 in the chat: 4 correct, 1 partial (q3).
- Write all prose in ASD-STE100 style (from `PREFERENCES.md`).
