# Mission: Python internals

## Why
The learner uses dicts in many classes and projects and wants to stop treating them as magic. Knowing what CPython really does should also help them reason about performance in later projects.

## Success looks like
- Explain, without notes, how CPython stores and finds a key in a dict, and why it keeps insertion order.
- Predict when a dict will resize or use more memory, and why.
- Use that knowledge to make or explain a performance choice in one of their own projects.

## Constraints
- Learning out of curiosity, alongside classes and projects, so lessons stay short (about 15 minutes).
- Has never read CPython source. Lessons trace the source for them instead of assuming they can read C.

## Out of scope
- Writing C extensions or changing CPython itself.
