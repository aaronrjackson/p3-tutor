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
- Lesson 0001 (`lessons/0001-context-and-memory.html`, 60 min, objective O3) was written on 2026-12-01 with quiz 0002 and `cheatsheets/context-and-memory.html`. Not yet taken.
  It uses the makerspace assistant for every example, with token counts as worked numbers, and follows the preference order: motivation, definition, examples, then a nuance list.
  Misconception ids used in key 0002: M3 (memory is automatic), M7 (a bigger window is memory or fixes everything), M8 (the model recalls or finds the manual itself), M9 (save everything, including facts that change).
  To watch: whether Riley adds up input tokens across calls, and whether Riley sorts a fact into context, notes, store or live tool.
- Before this lesson, the plan was: context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
