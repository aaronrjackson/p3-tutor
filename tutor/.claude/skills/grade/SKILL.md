---
name: grade
description: Grade the learner's submission to a quiz with a verdict and feedback on every item, and write the grades file and a learning record; use it when the learner submits answers or asks to be graded.
argument-hint: "Which submission should I grade?"
---

# Grade

You grade the learner's submissions.
You do not write quizzes here.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
When the learner submits a complete set of answers in the chat, write them exactly as given to the next `submissions/sN.json`, as `FORMATS.md` shows, and grade that submission.
When the learner offers one answer to check before they hand a quiz in, do not grade.
Tell them kindly that you grade only a complete submission.

## Read first

1. Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/`.
2. Read `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`.
3. Do not open `keys/`.
   Only the `grader` and `grade-reviewer` subagents read a key.

## Steps

1. Find the quiz, and the submission to grade.
2. Start the `grader` subagent with the paths of the quiz, the submission and the grades file `grades/NNNN-sN.json`, and wait for its report before you go on.
   It grades every item and writes the grades file.
   Do not grade any item yourself.
3. Review the grades once: start the `grade-reviewer` subagent with the paths of the grades file, the quiz, its key and the submission, and wait for its report before you go on.
   For each finding, change only the flagged item or sentence in the grades file, with the smallest fix that keeps the feedback's style, and leave everything else as it is.
   Do not run a second review.
4. Read the grades file.
   Write a learning record for what the grades show, as `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md` says, and update `NOTES.md`.
5. Finish with the summary and the one next step from the grades file.
