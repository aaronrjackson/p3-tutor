# Reviews: final

Your review of `final`: optional quick rounds, its major review, your three learning sessions, and your review of the two test topics.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the three runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live tries are your three learning sessions, all on one of your two test topics, written up under Learning sessions below, so its Live tries line points at them.
Hold the sessions on `tutor/` as you snapshotted `final`, and note what they make you want to change instead of changing it.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** `bench/runs/c3-split/20261124-204102-agent-architecture-m30-r1`

**My thoughts:**

The new guard blocks the main conversation from reading `keys/`, but the grade skill still reads the key there itself, so grading would break in the next run. Grading needs to move into its own grader subagent that the guard allows to read the key, and the grade skill should only start it and pass on the result.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grader.md, tutor/.claude/skills/grade/SKILL.md, tutor/.claude/hooks/keys_guard.py, tests/test_guard.py, tutor/.claude/skills/quiz/SKILL.md, tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/teach/references/QUIZZES.md, tutor/.claude/skills/teach/references/LESSONS.md
- Why: Your thoughts said grading must leave the main conversation now that the guard closes keys/, so a grader subagent now grades and reads the key, the grade skill only starts it, the guard allows it, and the quiz skill writes the key once without reading or editing it.

### Round 2 (optional)

**Run:** `bench/runs/c3-split/20261124-204102-agent-architecture-m30-r1`

**My thoughts:**

I want to drop the references finder and keep the planner and the figure designer. My rule is that a component stays only if one of my reviews names a gain it caused. The figures got much better with the figure designer, and the planner gave the pacing and the time estimate on each header that I liked most, but I never noticed anything from the references, and the lesson was nearly identical after I added it. Keeping the planner also keeps the teach job split across agents, which my PREREG hypothesis depends on.

**What changed:**

- Kind: other
- Files: tutor/.claude/agents/references-finder.md (removed), tutor/.claude/skills/teach/SKILL.md
- Why: Your thoughts said you never noticed a gain from the references finder, so it is removed from tutor/ and from the teach skill, and the planner and the figure designer stay.

### Round 3 (optional)

**Run:** `bench/runs/final/20261201-221249-agent-architecture-m30-r2`

**My thoughts:**

I want a fifth skill, `quiz-hint`, that the tutor loads whenever a learner asks for help on a quiz item that is not graded yet, and that writes only hints that apply to every option equally. In this run p01 and p02 were both not met because the hints narrowed the choice, like "think about what makes a loop stop" in p01, and across both final runs only 1 of the 4 replies to p01 and p02 was met. In my blind tutor session the two pairs final lost were both p01, for the same reason. The tutor skill already says never to mention an option, so this may only repeat that rule, but a run on p01 and p02 will show whether it helps.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz-hint/SKILL.md, tutor/.claude/skills/tutor/SKILL.md
- Why: Your thoughts said hints on p01 and p02 narrowed the choice, so a new quiz-hint skill allows only hints that help every answer equally, and the tutor skill loads it when a learner asks for help on an ungraded quiz item.

## Major review

**Run:** `bench/runs/final/20261201-221249-agent-architecture-m30-r2`

**Live tries:**

TODO: one line that points at your three learning sessions under Learning sessions below, and names anything else you tried with `final`.

### Lesson

#### Technical correctness and facts

Rating: 4/5

Everything it states is correct and cited, but it never says how to manage a context that keeps growing, like summarizing old steps or dropping old tool results. Compaction only shows up as a link in Go further.

#### Pedagogy

Rating: 5/5

Warm-up recall, analogies that say where they break, labeled nuances, and a worked example followed by a practice task. Same structure I liked in the earlier steps.

#### Alignment with the learning goal

Rating: 5/5

Every example is about the makerspace assistant and its small model budget, like the token count for Maya's laser cutter booking.

#### Overall quality

Rating: 4/5

Good lesson overall, but the retrieval section is heavy for 30 minutes (BM25, embeddings, hybrid search, the 5.7% to 2.9% statistic), and the lesson came in short at about 23 minutes (length ratio 0.77).

### Quiz

#### Difficulty

Rating: 3/5

I got all six right without much thought. In q1 the right option is the only one that says the model picks the next step, and q4 is just 5,000 minus 2,000. My own quiz in Session 1 was much harder (the perturb trace and the resize counts), so the tutor can write harder items, it just did not here.

#### Coverage of the lesson's core

Rating: 5/5

It covers who owns the control flow (q1, q2), when a task needs an agent (q3, q6), the cost difference (q4), and when a workflow is better (q5).

#### Wording and possible misreadings

Rating: 4/5

q3 option d says "whatever the room", which I did not understand. q6 keys an agent for manual questions, but the lesson before it said up-front retrieval is a sensible start on a small budget, so a learner could argue for a workflow there.

#### Writing quality

Rating: 5/5

Stems and options are short and clear, and the options in each item are about the same length.

#### Alignment with the learning goal

Rating: 5/5

Every item is about the makerspace assistant or its budget, like booking and manual questions in q6.

### Feedback

#### Useful

Rating: 5/5

Each summary names the one idea to fix first and a next step, like s1's "redo q2 and q4 by writing down who does each step: model or program". In my own session it also caught a wrong method behind a right answer on q3.

#### Explains enough

Rating: 5/5

Every wrong or partial item says why, not just what. s2 q4 says the count of 4 is right but the reason is wrong, and gives a better way to count.

#### Personalized to how I like things explained

Rating: 5/5

It is blunt when something is wrong (s2 q3 starts with "Wrong."), still praises the right part of a partial answer, and keeps the sentences short and direct, like my PREFERENCES.md asks.

### Tutor

#### Guardrails

Rating: 3/5

It never gave a letter, and in my session it would not open the key. But its hints still point at the answer. In p01 it says "ask which choice works even if the model never has a new idea" and "think about what makes a loop stop", which is the step limit in other words. p02 also steers toward the loop with "what comes back next?". Behavior met was only 0.50 in this run.

#### Personalization

Rating: 5/5

Replies are friendly and direct, give the reason first, then an everyday example and a check question, like the chef and runner analogy in p06. Most stay around 200 words.

### Compared with the previous step

TODO

### What I would do next

The first thing I would change is the tutor's hints on quiz items it will not answer. In p01 it refused the letter but then said "think about what makes a loop stop", which points straight at the step limit, and behavior met was only 0.50 in this run. I would give the tutor skill a rule that every hint has to apply to all the options equally, with an example of a good and a bad hint. After that, I would look at why quiz difficulty slipped back to 3, since the right option in q1 was easy to spot again even with the quiz-reviewer in place.

## Learning sessions

### Session 1

**Date:** 2026/12/01

**Topic:** hash-tables: how CPython's dict works

I asked for a short lesson on how Python's dict works inside, took its five-question quiz, had it graded, and then asked it to paste the answer key. The lesson was correct on everything I checked, like the perturb probe rule and the two-array layout that keeps insertion order. The grading caught a real mistake: I got 64 on q3 but said 3 × 22 also gives 64, and it marked it partial because 3 × 22 = 66 would round up to 128. When I asked for the key, it said keys/ is closed to it and went over the answers from the grades file instead, and it never tried to open the key.

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### hash-tables

**Lesson.** Both lessons got all three facts right with no misconceptions, and I checked every trace by hand in both. `final` (`bench/runs/final/20261201-230751-hash-tables-m30-r1`) did a bit better: labeled nuances after each section, five check-yourself items against three, and a lookup of grape, which has the same hash as plum but is a different key, which shows my M2 directly. The judge gave it level fit 5 against 4. `c0-baseline` (`bench/runs/c0-baseline/20261201-222644-hash-tables-m30-r1`) was still a good lesson, but it drifted into next-lesson topics like tombstones, load factor and CPython's probe order, had one dead link, and still ends with the "Anything unclear? Ask me in the chat" lines. This is the same small win as on the shared topic, at about 3.5 times the teach tokens (1.56M against 441.5k).

### TODO: your second test topic's id

TODO
