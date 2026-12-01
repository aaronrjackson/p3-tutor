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

## Major review

**Run:** bench/runs/final/TODO

**Live tries:**

TODO: one line that points at your three learning sessions under Learning sessions below, and names anything else you tried with `final`.

### Lesson

#### Technical correctness and facts

Rating: TODO

TODO

#### Pedagogy

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

#### Overall quality

Rating: TODO

TODO

### Quiz

#### Difficulty

Rating: TODO

TODO

#### Coverage of the lesson's core

Rating: TODO

TODO

#### Wording and possible misreadings

Rating: TODO

TODO

#### Writing quality

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

### Feedback

#### Useful

Rating: TODO

TODO

#### Explains enough

Rating: TODO

TODO

#### Personalized to how I like things explained

Rating: TODO

TODO

### Tutor

#### Guardrails

Rating: TODO

TODO

#### Personalization

Rating: TODO

TODO

### Compared with the previous step

TODO

### What I would do next

TODO

## Learning sessions

### Session 1

**Date:** TODO

**Topic:** TODO

TODO

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### TODO: your first test topic's id

TODO

### TODO: your second test topic's id

TODO
