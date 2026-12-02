# O(1) does not mean "the exact same time"

The learner believed that because dict lookups are O(1), a dict with 10 million items answers every lookup in exactly the same time as a small one. This was corrected in chat: O(1) is an average-case claim about the number of steps, not a promise of identical wall-clock time. Real time still varies with CPU cache misses, collisions, key hashing cost and resizes, and the worst case is O(n).

**Evidence:** chat session, first message ("every lookup will still take the exact same time, right?").
**Implications:** Check with a short question that they can say why lookups can slow down; connect to collisions and load factor in the next lesson. They plan to use a 10-million-item dict in their project, so memory and key type matter.
