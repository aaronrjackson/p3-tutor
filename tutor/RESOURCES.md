# Python Internals Resources

## Knowledge

- [CPython source: Objects/dictobject.c (main branch)](https://raw.githubusercontent.com/python/cpython/main/Objects/dictobject.c)
  The dict implementation, with long design comments at the top: the compact layout, the four slot states, the perturb probe sequence, USABLE_FRACTION (2/3) and GROWTH_RATE (used*3). Use for: any claim about what CPython's dict really does.
- [CPython source: Objects/dictnotes.txt](https://raw.githubusercontent.com/python/cpython/main/Objects/dictnotes.txt)
  Notes on how dicts are used in real programs and which parameters can be tuned. Use for: why the defaults are what they are.
- [Python 2.4 era dictobject.c (Stackless tag)](https://svn.python.org/projects/stackless/tags/python-2.44/Objects/dictobject.c)
  An old copy of the dict source with the comment on why CPython chose open addressing over chaining. Use for: that design choice, in the authors' words.
- [Raymond Hettinger, "More compact dictionaries with faster iteration" (python-dev, 2012)](https://mail.python.org/pipermail/python-dev/2012-December/123028.html)
  The original proposal for the indices-plus-entries layout, with the timmy/barry/guido example and memory figures. Use for: why insertion order fell out of a memory optimization.
- [Python docs: Built-in Types, Mapping Types (dict)](https://docs.python.org/3/library/stdtypes.html)
  The official guarantee that dict order is insertion order since 3.7, and how update and delete affect order. Use for: what the language promises, as opposed to what CPython happens to do.
- [Python docs: Data model, object.__hash__](https://docs.python.org/3/reference/datamodel.html)
  States that str and bytes hashes are salted per process and why. Use for: hash randomization and the hash/equality contract.
- [Python docs: Command line and environment, PYTHONHASHSEED](https://docs.python.org/3/using/cmdline.html)
  How to fix or disable the hash seed. Use for: reproducible hashing in tests.
- [PEP 456: Secure and interchangeable hash algorithm](https://peps.python.org/pep-0456/)
  Why CPython moved str and bytes hashing to SipHash in 3.4. Use for: the history of the hash-flooding fix.

## Wisdom (Communities)

- [Python Discourse](https://discuss.python.org/)
  The official Python forum, where core developers answer. Use for: questions about CPython internals and design choices.
