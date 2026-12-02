# Hash Tables Resources

## Knowledge

- [Stanford CS106B, Hashing lecture (archive)](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1268/lectures/24-hashing/)
  Narrative lecture with worked insert and lookup for linear probing and separate chaining, plus load factor and runtimes. Use for: collisions, both policies, deletion with dirty flags.
- [Princeton COS 226, Hash Tables slides (Sedgewick and Wayne)](https://www.cs.princeton.edu/courses/archive/fall25/cos226/lectures/34HashTables.pdf)
  Formal slides: separate chaining as an array of linked lists, linear probing, collisions are unavoidable. Use for: precise definitions and analysis.
- [Python docs: Time complexity of operations on built-in types](https://docs.python.org/3/builtins/time-complexity.html)
  Official page: dict operations are O(1) on average and O(n) when every key hashes to the same value. Use for: why a dict can get slow.

## Wisdom (Communities)

- [r/learnpython](https://www.reddit.com/r/learnpython/)
  Beginner-friendly, moderated Python community. Use for: asking why a dict or set behaves as it does.

## Gaps

- No source yet for how CPython's dict probes (it does not use plain linear probing). Needed for a later lesson.
