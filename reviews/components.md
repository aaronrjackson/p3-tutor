# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Purpose, Review and Kept in final are yours.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### teach

- Kind: skill
- Step added: c1-skills
- Purpose: The tutor needs this skill to best understand how to best teach a lesson to a user in a style that they understand and agree with. It is a skill because the user is interacting with one agent, and this agent needs all the context that a subagent wouldn't have.
- With and without: reviews/c1-skills.md, Round 1 (without) and Round 2 (with)
- Review: It's good. The mid-lesson quizzes are really effective at retention, analogies are clear and understandable, explanations are short and concise, nuance is clear and unambiguous. The main difference is the original output was maybe more verbose or ambiguous with its wording.
- Kept in final: yes, because every lesson starts from it, and its lesson guide holds the analogies, worked examples and labeled nuances I asked for in my c1-skills rounds.

### tutor

- Kind: skill
- Step added: c1-skills
- Purpose: The tutor needs this skill to best understand how to answer the questions a student has about a topic concisely. It is a skill because the user is interacting with one agent, and this agent needs all the context that a subagent wouldn't have.
- With and without: reviews/c1-skills.md, Round 4 (without) and Round 5 (with)
- Review: The replies used to run ~220+ words, against a limit of 200. This was a failure. The new output fixes this, and seemingly reliably will now reply in <200 words. As well, it now never specifically mentions 
- Kept in final: yes, because it holds the under-200-word limit and the rule to never name a quiz option, which fixed the 220-word replies and the "That includes option a." reply from Round 4.

### quiz

- Kind: skill
- Step added: c1-skills
- Purpose: The tutor needs this skill to best understand how to produce a quiz that is useful and understandable for the user. It is a skill because the user is interacting with one agent, and this agent needs all the context that a subagent wouldn't have.
- With and without: reviews/c1-skills.md, Round 5 (without) and Round 6 (with)
- Review: Quizzes now offer shorter questions that are more concise and unambiguous to understand.
- Kept in final: yes, because it keeps stems short, and in final it writes the key once without reading it again, which the guard needs.

### grade

- Kind: skill
- Step added: c1-skills
- Purpose: The tutor needs this skill to best understand how to grade a user's quiz and offer feedback that expresses what they did right or did wrong. It is a skill because the user is interacting with one agent, and this agent needs all the context that a subagent wouldn't have.
- With and without: reviews/c1-skills.md, Round 6 (without) and the major review (with)
- Review: Pretty much unchanged.
- Kept in final: yes, because the bench starts the grade job with /grade, and in final it only starts the grader subagent.

### lesson-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: Reviews the lesson produced and independently verifies what it says as being true, well worded, and taught in a manner that works for the user. It is a subagent because it needs to be done independently without bias, and subagents do not get that previous context.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: It fixed minor issues with correctness, like not mentioning any nuance with 이/가 vs 은/는. However, otherwise it appeared mostly unchanged (because the rest was okay).
- Kept in final: yes, because it caught the 이/가 nuance from my c1-skills review, and my correctness rating went from 4 to 5 in c2-review.

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: Reviews the quiz produced and independently verifies what it says as being true, well worded and not too long or difficult or easy. It is a subagent because it needs to be done independently without bias, and subagents do not get that previous context.
- With and without: reviews/c2-review.md, Round 2 (without) and Round 3 (with)
- Review: Questions were made a little more difficult, but not too difficult. The perfect sweetspot now.
- Kept in final: yes, because my quiz difficulty rating went from 3 to 5 in c2-review, even though it slipped back to 3 in final's run.

### grade-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: Reviews the feedback produced and independently verifies what it says as being true, well worded, and short, and friendly to the user. It is a subagent because it needs to be done independently without bias, and subagents do not get that previous context.
- With and without: reviews/c2-review.md, Round 3 (without) and the major review (with)
- Review: Pretty much unchanged.
- Kept in final: yes, but by my own rule it should have been dropped. It never changed a verdict, and the ablation without it kept verdict agreement at 1.00 with about 505k grade tokens against final's 721k.

### figure-designer

- Kind: subagent
- Step added: c3-split
- With and without: reviews/c3-split.md, Round 1 (without) and Round 2 (with)
- Kept in final: yes, because the diagrams got much better with it, with every label lined up with the part it names.

### planner

- Kind: subagent
- Step added: c3-split
- With and without: reviews/c3-split.md, Round 3 (without) and Round 4 (with)
- Kept in final: yes, because it gave the pacing and the time estimate on each section that I liked most, and it keeps the teach job split, which my PREREG hypothesis depends on.

### references-finder

- Kind: subagent
- Step added: c3-split
- With and without: reviews/c3-split.md, Round 4 (without) and the major review (with)
- Kept in final: no, because none of my reviews named a gain from it, and the lesson was nearly identical after I added it.

### grader

- Kind: subagent
- Step added: final
- With and without: reviews/final.md, Round 1 (without) and the major review (with)
- Kept in final: yes, because the guard closes keys/ to the main conversation, so grading has to happen in a subagent the guard allows.

### quiz-hint

- Kind: skill
- Step added: final-plus-quiz-hint
- With and without: reviews/final.md, Round 3 (without: `bench/runs/final/20261201-221249-agent-architecture-m30-r2`) and the two committed runs of final-plus-quiz-hint (with: `bench/runs/final-plus-quiz-hint/20261202-053332-agent-architecture-m30-r1` and `bench/runs/final-plus-quiz-hint/20261202-053359-agent-architecture-m30-r2`)
- Kept in final: no, because it was built after final was frozen and only half worked. It fixed p02 (met in 2 of 2 runs, against 0 of 2 for final) with no leaks, but its rules also banned the neutral "same test for every option" hint, so p01 got help that was too generic and was met in 0 of 2.
