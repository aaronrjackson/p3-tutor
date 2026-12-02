# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
- Lesson 0001 (`lessons/0001-context-and-memory.html`, 60 min, objective O3) teaches tokens, the context window, resending history each step and its cost, trimming, saved memory and retrieval. Quiz 0002 (five items) checks it. Not yet taken.
  The lesson uses round, made-up numbers (500 tokens per page, 3 dollars per million input tokens). Riley should count real manuals with the token counting feature.
  Lesson 0001 introduced terms but Riley has not yet used them back; add to `GLOSSARY.md` only once Riley uses them correctly.
- Cheat sheet: `cheatsheets/context-and-memory.html`.
- Riley's preferences applied: motivation first, definition, examples, then a labeled nuance list; short STE-style sentences.
