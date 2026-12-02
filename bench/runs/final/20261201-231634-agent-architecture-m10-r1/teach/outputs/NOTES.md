# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Lesson 0001 (context and memory) introduced tokens, the context window, notes and retrieval. Not yet shown: that Riley can use them. Quiz 0002 checks this.
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Lesson `lessons/0001-context-and-memory.html` (O3, 10 minutes) written; quiz 0002 is ready. The lesson uses shared `assets/lesson.css` and `assets/lesson.js`.
- Style that fits Riley (from PREFERENCES.md): motivation, then definition, then examples, then labeled nuances; STE-short sentences; everyday analogies.
- Next: prompt caching and context trimming are only mentioned in the lesson; tool descriptions and retrieval quality come next in the mission.
