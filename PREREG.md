# Pre-registration: the length study

This file is for 598E students, for whom the length study is the required rider, and for 498E students who chose it as their stretch.
Everyone else can ignore it or delete it.

A pre-registration is a claim you write down, with the analysis that will judge it, before you can see the answer.
Its value is that the claim can be wrong in a way anyone can check, and that you cannot bend it afterwards to fit the numbers.
A clear "no difference as large as the one I cared about" scores as well as a confirmation, so you have no reason to hedge.

**Git history is how I will know the order.**
Fill in sections 1 to 4 and commit this file before the first of the eight length-study runs.
`uv run p3 check --final` reads `git log` and confirms that the commit came first.
After that commit, do not edit sections 1 to 4.
If something must change, add a dated entry in section 6 and leave the original as it was.
Section 5 you write at the end, after the runs and the comparisons.

Each section that needs your words ends with a marker line.
Replace that line with your answer; `uv run p3 check --final` fails while one is left.

The design is fixed: two configs, two lengths, two teach-only runs in each cell, on the shared topic.

| | 10 minutes | 60 minutes |
|---|---|---|
| `c1-skills` | 2 runs | 2 runs |
| `final` | 2 runs | 2 runs |

```
uv run p3 bench --config c1-skills --only teach --minutes 10 --repeats 2
uv run p3 bench --config c1-skills --only teach --minutes 60 --repeats 2
uv run p3 bench --config final --only teach --minutes 10 --repeats 2
uv run p3 bench --config final --only teach --minutes 60 --repeats 2
```

After the runs, one blind comparison per length, each pairing only the study's teach-only runs at that length, two pairs each:

```
uv run p3 compare c1-skills final --job teach --teach-only --minutes 10
uv run p3 compare c1-skills final --job teach --teach-only --minutes 60
```

The 30-minute point comes from the ladder's full runs of `c1-skills` and `final`, so it needs no runs of its own.
These two sessions are your second blind comparison of the project, beside `c0-baseline` against `final`, and you make no other on top.
The numbers for every cell come from one command:

```
uv run p3 report --configs c1-skills,final --teach-only
```

---

## 1. Hypothesis

One or two sentences: as the requested length grows from 10 to 60 minutes, which config loses more quality, in which measure, and why you expect it.
For example: "The single-agent `c1-skills` loses more than `final` as lessons get longer, because one context writing a 60-minute lesson drifts from the plan, so its `teach_facts_correct` falls further from 10 to 60 minutes, and `final` wins more of the blind pairs at 60 minutes than at 10."
It should be something you could be wrong about.

I expect the `c1-skills` tutor to lose more than `final` in regards to teach misconceptions as the lessons get longer. This is because the `c1-skills` will have one large context in a single agent that grows as the length increases, and it's more likely to forget things or make mistakes as a result as opposed to `final` which is comprised of multiple agents with their own context that should be smaller comparatively.

---

## 2. The smallest difference that matters

Choose one primary measure now, so you cannot pick the better one afterwards, and say how large a difference in it would matter to a learner, and why that size.
Call it Δ (delta).

Know what two runs per cell can show before you choose.
There are two blind teach pairs at each length, and even 2 of 2 for one config has a two-sided sign-test p-value of 0.5, so no single length can settle a preference on its own.
Across both lengths there are four pairs: 4 of 4 gives a p-value of 0.125, so these pairs can only suggest a preference.
An objective measure, such as `teach_facts_correct` or the judge's level fit, gives two numbers per cell, and you can see a difference only when it is larger than the spread between the two runs.
So choose a Δ that is large enough to matter and large enough for two runs to see.

My primary measure is # of misconceptions. If Δ = 0.5, which represents any change at all in the # of misconceptions, it is a meaningful difference. It matters to a learner because, in previous runs, the # of misconceptions was 0. Any wrong belief means that the model has regressed in quality as a result of the longer length.

---

## 3. The measures

Name each measure you will report, and how you will compute it.
At least these:

- **Your primary measure** from section 2, per cell, as the mean and the range of the two runs.
- **The blind comparison** of `c1-skills` against `final` at each length, one session per length, never across lengths, and `final`'s share of the non-tie picks at each.
- **Length accuracy:** `teach_length_ratio` per cell, the lesson's estimated reading time against the minutes requested.
  It is a rough estimate at 150 words a minute, and a "60-minute" lesson that is really 35 confounds every other measure, so say now what you will do with a cell whose lessons miss their length.
- **Cost against length:** tokens per minute of lesson for each config, and whether `final`'s overhead grows in step with length or faster.
  Say whether you divide by the minutes requested or by the estimated minutes.

My primary measure is misconceptions. For each cell, report the mean of the two counts and the range, from lowets to highest.

I will use the `p3 compare` command to show the lessons without knowing which config made which. I will report final's share of the picks that were not ties, at each length, one session per length.

If it doesn't meet the length accuracy, I wil choose to report it anyways.

I will divide tokens by minutes requested.

---

## 4. The analysis, and what each result will mean

The comparison is the change from 10 to 60 minutes in your primary measure, for each config, read against the spread of the two runs.
Write the rule now.
This is the default rule, and you can tighten it, but do not loosen it after you see your numbers.

| The result | I will say |
|---|---|
| the two configs' changes differ by Δ or more in the direction I predicted, and the two runs' ranges at 60 minutes do not overlap | supported |
| they differ by Δ or more in the other direction, and the ranges at 60 minutes do not overlap | contradicted: the opposite holds on these runs |
| they differ by less than Δ | no difference as large as Δ on these runs, with the ranges reported |
| anything else | inconclusive with two runs per cell, and I say so |

Then name the threats to validity you will report (lecture 22): blinding failures (your could-tell share at each length), judge bias toward longer outputs (lecture 24), the rough length estimate, and two runs per cell.
Say which one worries you most for your hypothesis.

I will keep the default rule. The change for each config is its mean misconceptions at 60 minutes minus its mean at 10 minutes. Ranges that touch, such as 0 to 1 and 0 to 0, count as overlapping. If a 60-minute cell's length ratio is below 0.6, I will call the result inconclusive.

I will report my could-tell share at each length, judge bias toward longer outputs, the rough 150 words a minute estimate, and two runs per cell.

Two runs per cell worries me most. Previous runs had 0 misconceptions, so a single misconception in one run moves the mean by 0.5, which is all of Δ.

---

## 5. Outcome (write this after the fact)

What did each measure show, cell by cell?
Which row of the table in section 4 is it?
Did the lessons meet their lengths, and what did the cost per minute of lesson do?
What would you do next, and what would you want a reader to take from this?

Misconceptions were 0 in every cell: c1-skills 0 (range 0 to 0) at 10 and 60 minutes, and final 0 (range 0 to 0) at 10 and 60 minutes, so both changes were 0 and the difference was 0. In the blind comparisons final got 1 of 2 non-tie picks at 10 minutes and 1 of 2 at 60 minutes, but I could tell which config made which in all 4 pairs.

By my section 4 rule this is inconclusive, because final's 60-minute cell had a length ratio of 0.59 (0.54 to 0.65), below 0.6. Without that rule it would be the "no difference as large as Δ" row. The lessons met their length at 10 minutes (0.92 and 0.94) but not at 60 minutes (0.60 and 0.59), so neither config really wrote a 60-minute lesson.

Per minute requested, c1-skills used 41.1k tokens at 10 minutes and 13.6k at 60, and final used 127k and 33.3k. final's overhead went from 3.1x to 2.45x, so it grew slower than length, not faster.

Next, I would fix the length first, since both configs stop around 35 minutes when asked for 60, and pick a measure that is not already at its floor, like teach facts or level fit, with more than two runs per cell. What I want a reader to take from this: misconceptions were 0 in every run, so this measure could not show drift, and the two configs did not differ on it at any length.


---

## 6. Amendments

Dated entries only, one per change, each saying what changed and why.
Leave this section as it is if nothing changed.
