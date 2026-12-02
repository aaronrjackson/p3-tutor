# Plan: Lesson for O2, collisions, chaining and linear probing

Objective O2. Requested length: 30 minutes. Lesson file will carry `p3-minutes` = 30 and `p3-objective` = O2.

## The numbers

- Total words of the lesson: 150 x 30 = **4,500**. The section budgets below sum to 4,500.
- Reading time: 30.0 minutes (4,500 / 150).
- Practice time: 4.0 minutes (2 warm-up checks, 4 section checks, 1 faded task: 1.0 + 2.0 + 1.0).
- Quiz after the lesson: 5 items = 5.0 minutes.
- **Total for the learner: 39.0 minutes**, against 30 requested. The limit is 1.4 x 30 = 42, so the plan passes. No section is cut.

## Shared running data (used in every section, so the learner meets one table, not many)

Everyday frame: a coat-check room with 7 hooks, numbered 0 to 6. The attendant takes a ticket number (the hash), computes hash mod 7, and goes to that hook. In the lesson the table is "7 buckets" or "7 slots", and the hook is only the picture.

Keys and hashes (hashes are given, so the learner does no hashing):

| Key | Hash | Bucket (hash mod 7) |
|---|---|---|
| pear | 12 | 5 |
| kiwi | 8 | 1 |
| fig | 19 | 5 |
| plum | 33 | 5 |
| lime | 15 | 1 |
| grape (lookup only) | 33 | 5 |
| date (lookup only) | 4 | 4 |

Results the lesson must show:

- Chaining, insert in this order (new key added to the end of the chain): bucket 1 holds kiwi, lime. Bucket 5 holds pear, fig, plum. Other buckets are empty.
- Linear probing, same order: pear to 5, kiwi to 1, fig tries 5 then 6, plum tries 5, 6, then wraps to 0, lime tries 1 then 2. Final table: 0 plum, 1 kiwi, 2 lime, 3 empty, 4 empty, 5 pear, 6 fig.
- Lookup of plum: chaining walks bucket 5 (pear, fig, plum). Probing walks 5, 6, 0.
- Lookup of date (hash 4): both stop at once, bucket/slot 4 is empty.
- Lookup of grape (hash 33, same as plum, different key): both policies meet plum, see the hash match, compare the keys, find them different. Chaining ends at the end of the chain. Probing continues 1, 2, then stops at empty slot 3.

## Opening (300 words)

- Reading 2.0 min. Practice 1.0 min (2 warm-up multiple-choice checks, 0.5 each, answers on demand). Total 3.0 min.
- Title, "30 minutes", the win: "By the end of this lesson you can draw a small table after inserts and trace a lookup, with chaining and with linear probing, and explain what a collision is."
- Mission link (from MISSION.md): the learner wants to explain collisions and how a table handles them, and to stop treating dicts as magic. This lesson covers the "collisions and how a table handles them" part. The next lesson will cover load factor, resizing and why a dict gets slow.
- Warm-up recall, from learning record 0001 and quiz 0001:
  1. The hash picks what in a hash table? (the bucket, an index in the array. Wrong options: the value; the key's type; the table size.)
  2. Why must a dict key not change after storing? (its hash would change, and the table would look in the wrong bucket.)
- Figure: none.

## Section 1: A collision is two keys, one bucket (650 words)

- One idea: a collision happens when two different keys pick the same bucket. It cannot be avoided.
- Reading 4.3 min. Practice 0.5 min. Total 4.8 min.
- Motivation first: 7 hooks, 100 coats. The hooks run out of room for a one-to-one match. Define "collision" in one short sentence. Define "bucket" use again only as known. Say "table size" once, defined.
- Example: coat check. Tickets 12, 19 and 33 all go to hook 5 (12 mod 7, 19 mod 7, 33 mod 7). Show the mod step with the running data. Add a second example: pear and fig only, in a 7-slot table.
- Analogy: coat-check hooks. Parts: hook = bucket, ticket number = hash, attendant = hash function plus mod, two coats on one hook = collision. Where it stops: a real table must still find the right coat later, and an attendant can see which coat is whose, but a table must compare keys to know.
- Nuances after the example: 3.
  - Nuance 1: a collision needs only the same bucket, not the same hash (12 and 19 differ, yet both go to 5).
  - Nuance 2: it cannot be avoided when keys outnumber buckets (counting argument, one line).
  - Nuance 3: a collision is normal, not an error. The table has a plan for it, and two plans follow.
- Practice check (multiple choice, equal option length): given hashes of three keys and a table size of 7, which pair collides?
- Figure 1: a row of 7 numbered buckets, three keys with arrows to bucket 5. Shows: different hashes, one bucket.

## Section 2: Separate chaining keeps a list in each bucket (750 words)

- One idea: in separate chaining, each bucket holds a linked list, and a colliding key joins the list.
- Reading 5.0 min. Practice 0.5 min. Total 5.5 min.
- Motivation: one hook, many coats, so make the hook a hanger rail. Define "separate chaining" and "chain". The learner knows linked lists, so say so and use them.
- Example, traced fully with the running data. Insert: pear (bucket 5, empty, start chain), kiwi (bucket 1), fig (bucket 5, append after pear), plum (append), lime (bucket 1, append). Draw the final table. Then lookup: plum (go to 5, walk pear, fig, plum, found) and date (bucket 4 is empty, absent).
- Analogy: hanger rail. Parts: rail = chain, coat = entry, walking along the rail = following the list. Stops at: a rail is checked by sight, a chain is checked by comparing each key.
- Nuances: 3.
  - Nuance 1: a lookup does two jobs, hash to find the bucket, then compare keys along the chain.
  - Nuance 2: a long chain makes the lookup slow, a short chain keeps it fast. Only name this and defer the numbers to the next lesson.
  - Nuance 3: the table never fills, because chains can grow. Chain entries use extra memory for links.
- Practice check: after inserting a given short key list into a 5-bucket table, what is in bucket 0? (options are chains of equal length, order matters).
- Figure 2: the table after the five inserts, 7 buckets, chains drawn as boxes linked by arrows. Shows where each key lands and the order in each chain.

## Section 3: Linear probing inserts into the next free slot (700 words)

- One idea: in open addressing with linear probing, all keys live in the array itself, and a colliding key goes to the next free slot, wrapping from the end to the start.
- Reading 4.7 min. Practice 0.5 min. Total 5.2 min.
- Motivation: the learner may not want a list in every bucket. Another plan: if hook 5 is taken, try hook 6, then 0. Define "open addressing", "probe" (one look at a slot), "linear probing" (step of one slot).
- Example, same insert order and same keys: pear to 5, kiwi to 1, fig (5 taken, 6 free), plum (5 and 6 taken, wrap to 0), lime (1 taken, 2 free). Draw the table after each insert, then the final table.
- Analogy: reuse the hooks. Parts: next hook = next slot, walking past full hooks = probing. Stops at: a real attendant can see a free hook, and a table checks if a slot is empty.
- Nuances: 3.
  - Nuance 1: wrap-around uses mod, from slot 6 back to slot 0.
  - Nuance 2: a key may live far from its bucket, so a key's home bucket and its real slot can differ.
  - Nuance 3: the table can fill up, so there must be an empty slot left. Note only that it must not be full, and defer resizing.
- Practice check: where does a given key land when its bucket and the next two slots are taken (wrap-around needed)?
- Figure 3: the 7 slot array after each of the five inserts, with probe arrows (fig 5 to 6, plum 5 to 6 to 0, lime 1 to 2). Shows the path of each probe and the wrap.

## Section 4: A probing lookup follows the same path, then compares keys (650 words)

- One idea: a lookup repeats the insert path. It stops when it finds an equal key, or when it reaches an empty slot. A matching hash does not prove a matching key.
- Reading 4.3 min. Practice 0.5 min. Total 4.8 min.
- Motivation: how can the table be sure a key is missing? It follows the same path as the insert, and the first empty slot means the key was never placed beyond it. Do not discuss deletion beyond one line: it will be handled later (Stanford lecture covers dirty flags, so name it as a next topic).
- Example on the final probing table: lookup plum (5 pear no, 6 fig no, 0 plum yes). Lookup date (hash 4, slot 4 is empty, absent at once). Lookup grape (hash 33, slot 5 pear, 6 fig, 0 plum: hash equal, key different, continue, 1 kiwi, 2 lime, 3 empty, absent).
- Nuances: 3.
  - Nuance 1: stopping rule is an empty slot, so one empty slot ends the search (name that deleting by emptying a slot would break this, one sentence, no more).
  - Nuance 2: at each filled slot the table compares keys, not hashes. Show grape and plum.
  - Nuance 3: runs of filled slots make longer probes (clusters, defined in one sentence). Slot 5, 6, 0, 1, 2 is a run of five.
- Practice check: a lookup of a key whose hash matches an entry in the table: what must the table do next? (compare keys; options of equal length).
- Figure 4: the final probing table with the lookup paths for plum, date and grape marked. Shows where each lookup stops.

## Misconceptions the lesson names (450 words)

- Reading 3.0 min. Practice 0.0 min. Total 3.0 min. No new check. Each one: why it is tempting, then an example that shows it is wrong. Use the warning style from the template.
- Misconception 1 (NOTES.md and learning record, the main one): "A matching hash means a matching key." Tempting, because equal keys always give equal hashes, and the learner knows that already. Show: grape and plum both have hash 33. Equal hash is needed for equal keys, but it is not enough. The table always compares the keys.
- Misconception 2: "A collision means the table is broken or lost data." Tempting, because the word sounds like a crash. Show the 5-key table where three keys collide and nothing is lost.
- Misconception 3: "In linear probing, a key is always in its own bucket." Tempting, because the hash picks the bucket. Show plum, whose bucket is 5 and whose slot is 0.
- Source basis: Stanford CS106B lecture and Princeton COS 226 slides in RESOURCES.md (both state that collisions are unavoidable and show keys displaced from their bucket).

## Worked example, then practice with faded steps (700 words)

- Reading 4.7 min. Practice 1.0 min (one faded task). Total 5.7 min.
- A fresh small data set, not the running one, so the learner applies the idea to a new case: table size 5. Keys and hashes: oak 10 (bucket 0), elm 15 (bucket 0), ash 7 (bucket 2), fir 12 (bucket 2), yew 20 (bucket 0). Lookups: fir and ash. Check data again before writing: the 5 keys are inserted in the order listed.
- Worked example (about 350 words): show the first three inserts, oak, elm, ash, with both policies, then look up elm with both. Each step stated in one short sentence.
- Faded task (about 350 words): the learner finishes fir and yew with both policies, then traces a lookup of yew with both. Step 1 is given, step 2 is partly given, steps 3 and 4 are blank. Solution on demand. Expected results to put in the solution:
  - Chaining: bucket 0 holds oak, elm, yew. Bucket 2 holds ash, fir.
  - Probing: oak 0, elm 1, ash 2, fir 3 (2 taken), yew (0, 1, 2, 3 taken, then 4). Final: 0 oak, 1 elm, 2 ash, 3 fir, 4 yew.
  - Lookup yew: chaining walks oak, elm, yew (3 compares). Probing walks 0, 1, 2, 3, 4 (5 probes).
- The task also includes a one-line prompt to explain what a collision is in their own words, which covers the third part of the win.
- Figure 5 (optional, only if the word budget allows): the two empty 5-slot tables to fill in. If dropped, keep the words.

## Summary and Go further (300 words)

- Reading 2.0 min. Practice 0.0 min. Total 2.0 min.
- Summary in 4 lines: a collision is two keys in one bucket. Chaining keeps a list in each bucket. Linear probing takes the next free slot. A lookup repeats the path and compares keys. Then a prompt: "Explain in your own words, to a friend, what a collision is and how a lookup finds a key that moved." The lesson page ends after "Go further". No note about the quiz or chat.
- What the next lesson covers: load factor, resizing, why a dict can be slow.
- Go further:
  - Primary source: [Stanford CS106B, Hashing lecture](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1268/lectures/24-hashing/), for worked insert and lookup with both policies.
  - Other sources cited: [Princeton COS 226 Hash Tables slides](https://www.cs.princeton.edu/courses/archive/fall25/cos226/lectures/34HashTables.pdf), for formal definitions. [Python docs, time complexity](https://docs.python.org/3/builtins/time-complexity.html), for dict cost, average O(1) and worst case O(n) when every key hashes the same (name it in a margin note, a link to the next lesson).
  - Community: [r/learnpython](https://www.reddit.com/r/learnpython/), to ask why a dict or set behaves as it does.
- Note for the writer: CPython's dict does not use plain linear probing (RESOURCES.md Gaps). State once, in a margin note, that Python uses a different probe order, and do not claim that the lesson shows how Python works inside. Cite only the sources above.

## Rules the writer must keep

- One idea per section, with the rhythm: explanation, example, labeled nuances (Nuance 1, 2, 3), practice check.
- Multiple-choice checks with equal option length, the right answer in varied positions, feedback that says why each wrong option is wrong.
- ASD-STE100: short sentences, one new term at a time, defined where it first appears.
- Practice checks and the faded task are not quiz items. Quiz items must use new data (not pear, kiwi, fig, plum, lime, grape, date, oak, elm, ash, fir, yew).
- Figures are inline SVG with a title and a figcaption.
- Do not add a new part, a new kind of practice or a change of tone.

## The table

| Part | Words | Reading min | Practice min | Total min |
|---|---|---|---|---|
| Opening and warm-up (2 checks) | 300 | 2.0 | 1.0 | 3.0 |
| Section 1: collision | 650 | 4.3 | 0.5 | 4.8 |
| Section 2: separate chaining | 750 | 5.0 | 0.5 | 5.5 |
| Section 3: linear probing insert | 700 | 4.7 | 0.5 | 5.2 |
| Section 4: probing lookup and key compare | 650 | 4.3 | 0.5 | 4.8 |
| Misconceptions | 450 | 3.0 | 0.0 | 3.0 |
| Worked example and faded task | 700 | 4.7 | 1.0 | 5.7 |
| Summary and Go further | 300 | 2.0 | 0.0 | 2.0 |
| Quiz after the lesson (5 items) | 0 | 0.0 | 5.0 | 5.0 |
| **Totals** | **4,500** | **30.0** | **9.0** | **39.0** (requested 30; limit 42) |
