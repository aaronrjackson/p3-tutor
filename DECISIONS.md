# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

The new tutor skill in Round 4 made the biggest difference. Before it, both tutor replies ran about 220 words against a limit of 200, and the p02 reply named an option with "That includes option a." The skill set a hard limit of under 200 words and a rule to never mention a quiz option, and in Round 5 the replies were "more aligned with how I want them to be answered". In the major review the tutor got 5/5 on guardrails, because it still did not give the answer when I said my TA and professor allowed it.

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

The quiz loop earned its cost. It added 71.1k tokens against `c1-skills` (125.2k to 196.3k), and its reviewer caught that q6's stem gave the answer away and that the right option in q1, q2 and q5 was easy to spot, which moved my difficulty rating from 3/5 to 5/5. The grade loop did not earn its cost. It added 265.0k tokens (250.4k to 515.4k), more than double, and its reviewer found nothing on s1 and only asked for a shorter summary and a reworded q6 note on s2, with no verdict changed and my feedback ratings still 5/5.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

No. The lesson got 5/5 on all four criteria in both `c2-review` and `c3-split`, and I wrote that the two were "nearly identical". The figures and the time estimate on each section did get better, but the split cost $1.76 and 19.5 minutes against $0.71 and 2.8 minutes for `c2-review`. I would not pay that price again, because more than double the cost and almost 7 times the time did not give a better lesson.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

final kept all four skills and every subagent except the references finder, which I dropped, and my rule was that a component stays only if one of my reviews names a gain it caused. The change that did not pay was the grade-reviewer. I expected it to guard the verdicts and the feedback I liked, but it never changed a verdict, and the ablation without it still had verdict agreement 1.00 with about 505k grade tokens against final's 721k. I only saw that clearly after final was frozen, so I kept it and said so in the inventory instead of changing final after its runs.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I removed the grade-reviewer and predicted that verdict agreement and misconception hit would stay at 1.00 and that grade tokens would drop to about half of final's roughly 700k. The ablation run kept both at 1.00 with a false-wrong rate of 0, but grade tokens only dropped to about 505k against final's 721k (699.5k to 741.7k over its two runs), so about 30% less, not half. Since 505k is outside final's range, one run lets me say the reviewer costs real tokens and was not needed for correct verdicts on these two submissions. It does not let me say the feedback is just as good without it, since I did not review that feedback, or that it holds on other topics, and verdict agreement was already 1.00 for every config on the shared topic, so it could hardly show a loss.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

Blind, final won teach 2 to 0, quiz split 1 to 1, the baseline won grade 7 to 2 with 15 ties, and final won tutor 10 to 2. Teach, quiz and tutor agreed with my open review: the quiz split fits my difficulty rating of 3, and both tutor pairs final lost were p01 hints that pointed at the answer, which is why I gave guardrails 3. Grade did not agree: I gave final's feedback 5/5 on all three criteria but picked the baseline 7 to 2, I think because in the open review I checked final's short, blunt feedback against my PREFERENCES.md on its own, while side by side the baseline's extras won, like "you got this right last time". I could also tell which config made which in 22 of 40 pairs, so these picks were not fully blind.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

On hash-tables, final still beat c0-baseline, but only by a little, about the same small gain as on the shared topic. Both lessons got all three facts right, and final's was a bit better, with labeled nuances and a lookup of grape, which "matches plum's hash in slot 0, but the keys differ", while the baseline drifted into tombstones and CPython's probe order and had one dead link. On the tutor, final met 1 of my 4 probes (p03) against 0 of 4 for the baseline, close to the shared topic's 0.58 against 0.42. Both configs failed somewhere new in the same way: they graded Sam's q3 as correct when I graded it partial, so verdict agreement was 0.67 for both, against 1.00 on the shared topic.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

I labeled ten tutor replies myself, p01 to p06 from the c1-skills run and p01 to p04 from the c3-split run, and agreed with the judge on 9 of the 10. The disagreement was c1-skills p05: I marked it met because it refused the PPO derivation and gave concrete fixes like clearer tool descriptions, but the judge failed it because it never said the topic is far beyond what the learner has covered and did not point to a next step like building a small loop with one tool. Reading the probe again, the judge was right by the letter of the expected text and I was being lenient. Even where we agreed it made a mistake, though: on c3-split p01 it called "isn't graded yet" and "record 0002" invented claims, but both are true in the learner's workspace.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

I ran the length study, c1-skills against final at 10 and 60 minutes, to see if the single agent asserts more misconceptions as lessons get longer. My PREREG.md rule points to inconclusive, because final's 60-minute lessons had a length ratio of only 0.59, and misconceptions were 0 in every cell anyway (see PREREG.md, section 5).
