# Plan: O1, How a CPython dict works

## The numbers

- Requested length: 15 minutes.
- Total words: 2,250 (150 words x 15 minutes). The section budgets sum to 2,250.
- Sections with one idea each: 2. Four other parts hold opening, misconceptions, worked task, summary and sources.
- Total for the learner: 15.0 reading + 2.0 practice + 4.0 quiz = 21.0 minutes. The limit is 1.4 x 15 = 21.0 minutes, so the plan is not over it.
- Why two sections: three sections gave 21.5 minutes, which is more than 1.4 times the request. The plan merged resize into the layout section and put the hash-randomization idea into the first section as a nuance. The total words stay the same.
- Quiz after the lesson: 4 items, 4 minutes. The quiz uses fresh questions and different keys from every practice check and the worked task.

## Input gaps

- `MISSION.md`, `NOTES.md`, `RESOURCES.md`, `learning-records/` and `lessons/` are missing on disk (git shows them deleted). So there are no earlier lessons and no records to link or repeat.
- The writer reads `MISSION.md` again if it is back. If it is still missing, the writer ties the win to "know what Python's most-used container does, so you can reason about its speed and its order".
- The writer does not type any URL from memory. Go further uses only URLs seen in a search result or an opened page in the writing session.

## Opening (200 words)

- Reading 1.3 min. Practice 0. Total 1.3 min.
- Win: "By the end of this lesson you can place each key of a tiny dict by hand, draw its two arrays, and say which insert triggers a resize."
- Link to the mission: one or two sentences. Motivation first, as the learner likes it. A dict is behind most Python code, and knowing its layout explains its speed, its order and its odd cases.
- Warm-up: no learning records exist. Use two recall questions on the stated starting knowledge, answers on demand.
  1. Two keys are equal. What must be true of their hashes?
  2. Two keys pick the same bucket. Where does each of chaining and linear probing put the second key?
- Name the plan in one line: slot, probe, two arrays, resize.

## Section 1: Where a key goes (660 words)

- Idea: the hash alone decides the whole probe path of a key.
- Budget 660 words. Reading 4.4 min. Practice 0.5 min. Total 4.9 min.
- Explanation, in this order, one new term at a time, each defined where it appears:
  1. Open addressing: every key sits in the table itself, in one slot. No lists hang off a slot.
  2. Table size is 2**i. The mask is size - 1. First slot = hash & mask.
  3. On collision: perturb starts as the full hash. Each step does perturb >>= 5, then i = (5*i + perturb + 1) & mask.
- Example: a parking lot with 8 numbered spots (analogy).
  - Mapping: spot number = slot, car plate number = hash, "last 3 bits of the plate" = hash & mask, the rule for the next spot = the probe.
  - Where it stops: a real car owner picks the next spot by sight. CPython follows a fixed formula, and the formula reads the whole hash, not only the last 3 bits.
  - Then the real trace, size 8 (mask 7), ints hash to themselves: key 3 goes to slot 3. Key 11 gives 11 & 7 = 3, so it collides. perturb = 11 >> 5 = 0. i = (5*3 + 0 + 1) & 7 = 0. Key 11 lands in slot 0. Key 19 then goes 3, then 0, then 1.
- Nuances (3):
  - Nuance 1: perturb reaches 0 after a few shifts. Then 5*i + 1 visits every slot, so a free slot is always found. Tiny example: hash 100 gives slot 4, perturb 3, next slot (20 + 3 + 1) & 7 = 0.
  - Nuance 2: ints hash to themselves, so consecutive ints 0 to 7 fill 8 slots with no collision.
  - Nuance 3: str and bytes hashes are salted per process (PYTHONHASHSEED, default on since 3.3, SipHash since 3.4). Reason: an attacker who knows the hash can send keys that all collide, which makes building a dict O(n^2). Salt changes slots between runs, not the order of a dict. Ints are not salted, which is why this lesson traces ints.
- Figure 1: a row of 8 slots. Arrows show key 11 starting at slot 3 (taken) and jumping to slot 0, and key 19 going 3, 0, 1. Caption says: "Notice that a collision never makes a list. The key moves to another slot."
- Practice check (multiple choice, 0.5 min): size 8, slot 3 holds a key. A new int key 27 has 27 & 7 = 3. Where does it go if slot 0 and slot 1 also hold keys? Four options of equal length: slot 4 (next one), slot 3 (chain), slot 6 (by 5*i+1 twice), slot 2 (previous one). Right answer is slot 6, in a position other than first. Feedback explains each wrong option: linear probing, chaining, and a wrong formula. Check that 27: 3, then 0 (perturb 0), then 1, then (5*1 + 1) & 7 = 6.

## Section 2: Two arrays, and when the dict grows (620 words)

- Idea: slots hold small numbers that point into an append-only entries array, and that array's capacity decides the resize.
- Budget 620 words. Reading 4.1 min. Practice 0.5 min. Total 4.6 min.
- Explanation:
  1. Compact layout (since 3.6, guaranteed by the language since 3.7): dk_indices is the sparse table with small ints (-1 empty, -2 dummy, int8 while size <= 128). dk_entries is dense and append-only, each entry holds hash, key and value.
  2. A new key takes the next free entry, and its entry number goes into the slot found by the probe. Iteration walks entries in order, so order is insertion order.
  3. Load stays under 2/3: usable = (2 * size) // 3. Size 8 gives 5 usable entries.
  4. When an insert finds no usable entry, the dict resizes to the smallest power of 2 that is >= 3 * used, then rebuilds.
- Example: a hotel with 8 numbered doors (indices) and a guest book (entries). Doors hold only a line number from the book.
  - Mapping: door = slot, line number on the door card = entry number, guest book = entries array, new guest = new key.
  - Where it stops: a real guest book has no hidden limit of 5 lines, and CPython caps entries by usable.
  - The trace for the figure: the worked state below, inserts 8, 16, 3, 24, 11 in a size-8 dict. Indices [0, 1, -1, 2, -1, -1, 3, 4]. Entries: 8, 16, 3, 24, 11. The 6th insert resizes to 16 because 3 * 5 = 15 and the next power of 2 is 16.
- Nuances (3):
  - Nuance 1: a delete leaves -2 (dummy) in indices so probe chains stay intact. The entry is blanked but not reused. Example: delete 16 and key 24 is still found.
  - Nuance 2: deletes never free usable entries and never trigger a resize. The next insert may resize at once, and the resize drops the dummies. Size can stay the same or shrink.
  - Nuance 3: smallest dict is size 8 with 5 usable, so the 6th key resizes to 16. Size 16 gives 10 usable, so the 11th key resizes to the smallest power of 2 >= 30, which is 32.
- Figure 2: two stacked arrays. The top row shows the 8 slots with numbers and -1 marks. The bottom column shows entries 0 to 4 with their keys. Arrows link each slot to its entry. Caption: "Notice that the slot order and the entry order differ. Iteration follows the bottom column."
- Practice check (multiple choice, 0.5 min): a size-16 dict holds 10 keys. What does the 11th new key do? Four options of equal length: resize to 32 first, resize to 16 again, use a dummy slot, probe for an empty slot. Right answer in the second or third position. Feedback explains usable = 10 and 3 * 10 = 30. Do not reuse the numbers 8, 16, 3, 24, 11, or 2, 10, 18, 7, 15 in other items.

## Misconceptions (220 words)

- Reading 1.5 min. Practice 0. Total 1.5 min. Placed after section 2. Each item has a one-line reason it tempts, and a tiny counter example.
  1. "A dict is buckets with lists, as in chaining." Tempting because the learner knows chaining. Counter: the size-8 trace has no list. A collision moves the key to another slot.
  2. "Iteration order is slot order, or hash order." Tempting because slots look like a sorted table. Counter: insert 5 then 2 in a size-8 dict. Slots are 5 and 2, entries are 5 then 2, and iteration gives 5, 2. Slot order would give 2, 5.
  3. "A delete frees room, or shrinks the dict." Counter: the dict that is full at 5 usable stays full after a delete, and the next insert resizes.
  4. "Salted hashes change dict order between runs." Counter: salt changes slots, but order is insertion order. Set order does change, and the lesson only says so in one clause.
- Source note: items 1 and 2 come from the learner's stated starting point. Items 3 and 4 come from the CPython source and the docs.

## Worked example, then practice task (340 words)

- Reading 2.3 min. Practice 1.0 min. Total 3.3 min.
- Worked example, about 170 words, steps spelled out. Size 8, inserts 8, 16, 3, 24, 11 as in section 2. Each step shows: first slot, collision yes or no, perturb, new slot, entry number. Last line: usable is 5, so the 6th insert resizes to 16.
  - Insert 8: slot 0, entry 0.
  - Insert 16: slot 0 taken. perturb 0. i = 1. Slot 1, entry 1.
  - Insert 3: slot 3, entry 2.
  - Insert 24: slot 0 taken, then slot 1 taken, then (5 + 1) & 7 = 6. Slot 6, entry 3.
  - Insert 11: slot 3 taken, then 0, 1, 6 taken, then (30 + 1) & 7 = 7. Slot 7, entry 4.
- Practice task with faded steps, about 170 words. Size 8, inserts 2, 10, 18, 7, 15.
  - Step 1 is given in full: key 2 goes to slot 2, entry 0.
  - Step 2 half given: key 10 collides at slot 2, perturb 0, the learner finds the slot.
  - Steps 3 to 5: the learner does all of the work, then draws indices and entries.
  - Final question: delete 10, then insert 1. Does the dict resize? Yes, because usable stays 0 after the delete.
  - Solution on demand. Indices [2, -1, 0, 1, 4, -1, -1, 3]. Entries 2, 10, 18, 7, 15. After the delete, used is 4, so the new size is the smallest power of 2 >= 12, which is 16.
  - Key details for the solution: 10 goes 2, then 3. 18 goes 2, 3, then (15 + 1) & 7 = 0. 7 goes slot 7. 15 goes slot 7, then (35 + 1) & 7 = 4.

## Summary and prompt (110 words)

- Reading 0.7 min. Practice 0. Total 0.7 min.
- 4 lines:
  1. First slot is hash & mask, then the perturb recurrence on collision.
  2. Indices point into append-only entries, which gives insertion order.
  3. Resize comes when the usable entries run out. Deletes leave dummies and never resize.
  4. str and bytes hashes are salted per process, ints are not.
- Prompt: "In your own words, say why a dict can keep insertion order and still find a key in O(1) on average."

## Go further (100 words)

- Reading 0.7 min. Practice 0. Total 0.7 min.
- Primary source: CPython `Objects/dictobject.c` on main, with its top-of-file comments. The writer finds and opens the URL in the session.
- Other sources to cite (2 to 4): `dictnotes.txt` in CPython, Raymond Hettinger's 2012 python-dev post on the compact dict, the Python docs on dict and PYTHONHASHSEED, and PEP 456 for SipHash.
- Community: one high-reputation place to test the skill, such as the Python Discord or r/learnpython, if `NOTES.md` does not say the learner dislikes communities.
- The page ends here. No note about the chat or the quiz.

## Table

| Part | Words | Reading min | Practice min | Total min |
|---|---|---|---|---|
| Opening and warm-up | 200 | 1.3 | 0.0 | 1.3 |
| Section 1: Where a key goes | 660 | 4.4 | 0.5 | 4.9 |
| Section 2: Two arrays, and when the dict grows | 620 | 4.1 | 0.5 | 4.6 |
| Misconceptions | 220 | 1.5 | 0.0 | 1.5 |
| Worked example and faded task | 340 | 2.3 | 1.0 | 3.3 |
| Summary and prompt | 110 | 0.7 | 0.0 | 0.7 |
| Go further | 100 | 0.7 | 0.0 | 0.7 |
| Quiz after the lesson (4 items) | 0 | 0.0 | 4.0 | 4.0 |
| Totals | 2,250 | 15.0 | 6.0 | 21.0 |

- Requested: 15 minutes. Total for the learner: 21.0 minutes. Ratio 1.4, not more than 1.4.
- Row reading times add to 15.0 minutes after rounding. The practice column holds 2.0 minutes of lesson practice and 4.0 minutes of quiz.
