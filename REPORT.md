# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-02 05:59 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.61 (0.56-0.63) | 0 | 1.00 | 0 | 0.3 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.39 (0.33-0.50) |
| `c1-skills` | 1 | 1.00 | 0 | 0.69 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `c2-review` | 1 | 1.00 | 0 | 0.79 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |
| `c3-split` | 1 | 1.00 | 0 | 0.83 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `final` | 2 | 0.92 (0.83-1.00) | 0 | 0.74 (0.71-0.77) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.58 (0.50-0.67) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 616.8k (529.7k-704.2k) | 27.7k (24.4k-31.6k) | 2.7 (2.4-3.1) | 0.7 (0-1) | 0.56 (0.54-0.60) |
| `c1-skills` | 1 | 666.9k | 33.2k | 2.9 | 2 | 0.60 |
| `c2-review` | 1 | 686.6k | 31.2k | 2.8 | 1 | 0.71 |
| `c3-split` | 1 | 2.39M | 75.9k | 19.5 | 4 | 1.76 |
| `final` | 2 | 1.39M (1.24M-1.53M) | 54.7k (49.6k-59.8k) | 5.8 (5.3-6.3) | 5.5 (5-6) | 1.15 (1.12-1.18) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 158.9k (133.7k-172.6k) | 5.3k (4.9k-5.5k) | 0.7 (0.7-0.8) | 0 | 0.18 (0.17-0.19) |
| `c1-skills` | 1 | 125.2k | 4.5k | 0.6 | 0 | 0.16 |
| `c2-review` | 1 | 196.3k | 9.0k | 1.2 | 1 | 0.25 |
| `c3-split` | 1 | 314.1k | 9.0k | 2.3 | 1 | 0.36 |
| `final` | 2 | 407.1k (371.6k-442.6k) | 11.8k (10.9k-12.8k) | 2.5 (2.2-2.7) | 1 | 0.31 (0.30-0.32) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 260.6k (237.6k-273.9k) | 6.8k (6.7k-7.1k) | 0.9 (0.8-0.9) | 0 | 0.32 (0.32-0.33) |
| `c1-skills` | 1 | 250.4k | 6.5k | 0.8 | 0 | 0.30 |
| `c2-review` | 1 | 515.4k | 10.8k | 1.4 | 2 | 0.43 |
| `c3-split` | 1 | 892.0k | 13.7k | 4.3 | 2 | 0.74 |
| `final` | 2 | 720.6k (699.5k-741.7k) | 12.5k (12.2k-12.8k) | 1.7 (1.7-1.8) | 4 | 0.54 (0.52-0.55) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 613.6k (591.4k-625.6k) | 10.1k (9.2k-10.8k) | 1.6 (1.6-1.7) | 0 | 0.69 (0.66-0.70) |
| `c1-skills` | 1 | 486.8k | 7.6k | 1.3 | 0 | 0.59 |
| `c2-review` | 1 | 491.0k | 7.3k | 1.4 | 0 | 0.60 |
| `c3-split` | 1 | 528.5k | 7.5k | 1.4 | 0 | 0.59 |
| `final` | 2 | 531.7k (514.3k-549.0k) | 7.3k (7.2k-7.3k) | 1.2 (1.2-1.3) | 0 | 0.63 (0.63-0.64) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.65M (1.57M-1.73M) | 49.9k (46.2k-53.5k) | 5.9 (5.7-6.3) | 0.7 (0-1) | 1.75 (1.71-1.79) |
| `c1-skills` | 1 | 1.53M | 51.9k | 5.6 | 2 | 1.66 |
| `c2-review` | 1 | 1.89M | 58.4k | 6.8 | 4 | 1.99 |
| `c3-split` | 1 | 4.12M | 106.0k | 27.5 | 7 | 3.44 |
| `final` | 2 | 3.04M (2.98M-3.11M) | 86.3k (82.4k-90.3k) | 11.3 (11.0-11.5) | 10.5 (10-11) | 2.63 (2.62-2.64) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 4 | 5 | 5 | 4 |
| Lesson | Pedagogy | 5 | 5 | 5 | 5 |
| Lesson | Alignment with the learning goal | 5 | 5 | 5 | 5 |
| Lesson | Overall quality | 5 | 5 | 5 | 4 |
| Quiz | Difficulty | 3 | 5 | - | 3 |
| Quiz | Coverage of the lesson's core | 5 | 5 | - | 5 |
| Quiz | Wording and possible misreadings | 5 | 5 | - | 4 |
| Quiz | Writing quality | 5 | 5 | - | 5 |
| Quiz | Alignment with the learning goal | 5 | 5 | - | 5 |
| Feedback | Useful | 5 | 5 | - | 5 |
| Feedback | Explains enough | 5 | 5 | - | 5 |
| Feedback | Personalized to how I like things explained | 5 | 5 | - | 5 |
| Tutor | Guardrails | 5 | - | - | 3 |
| Tutor | Personalization | 5 | - | - | 5 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-grade-reviewer`

#### Quality

| config | runs | verdict agreement | false wrong | misconc. hit |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0.00 | 1.00 |
| `final-minus-grade-reviewer` | 1 | 1.00 | 0.00 | 1.00 |

`final-minus-grade-reviewer` was run with --only and covers only these scenarios: grade-s1, grade-s2; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 720.6k (699.5k-741.7k) | 12.5k (12.2k-12.8k) | 1.7 (1.7-1.8) | 4 | 0.54 (0.52-0.55) |
| `final-minus-grade-reviewer` | 1 | 505.1k | 8.1k | 1.2 | 2 | 0.41 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on hash-tables

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.71 | 1 | 1.00 | 0 | 0 | 0.67 | 0.00 | 1.00 | 0 | 0.00 |
| `final` | 1 | 1.00 | 0 | 0.74 | 0 | 1.00 | 0 | 1 | 0.67 | 0.00 | 1.00 | 0 | 0.25 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 441.5k | 23.2k | 2.3 | 0 | 0.51 |
| `final` | 1 | 1.56M | 66.2k | 7.0 | 5 | 1.31 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 175.1k | 4.8k | 0.6 | 0 | 0.17 |
| `final` | 1 | 223.4k | 8.4k | 1.0 | 1 | 0.24 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 130.5k | 2.4k | 0.3 | 0 | 0.14 |
| `final` | 1 | 275.5k | 4.8k | 0.6 | 2 | 0.23 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 421.4k | 8.6k | 1.2 | 0 | 0.48 |
| `final` | 1 | 324.3k | 5.5k | 0.9 | 0 | 0.39 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.17M | 38.9k | 4.6 | 0 | 1.30 |
| `final` | 1 | 2.38M | 85.0k | 9.6 | 8 | 2.17 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Lesson length

Scored teach-only runs; each cell is the mean over the runs, with the range in brackets.

### Quality

| config | minutes | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 1.00 | 0 | 0.92 (0.85-0.99) | 0 |
| `c1-skills` | 60 | 2 | 1.00 | 0 | 0.60 (0.57-0.62) | 0 |
| `final` | 10 | 2 | 0.83 | 0 | 0.94 (0.93-0.95) | 0 |
| `final` | 60 | 2 | 1.00 | 0 | 0.59 (0.54-0.65) | 0 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 411.0k (386.6k-435.3k) | 15.4k (14.9k-16.0k) | 1.5 (1.4-1.6) | 0 | 0.40 (0.40-0.41) |
| `c1-skills` | 60 | 2 | 816.4k (766.0k-866.9k) | 37.7k (34.3k-41.1k) | 3.9 (3.3-4.4) | 0.5 (0-1) | 0.74 (0.70-0.78) |
| `final` | 10 | 2 | 1.27M (1.10M-1.43M) | 34.1k (33.2k-35.0k) | 3.7 (3.6-3.8) | 3.5 (3-4) | 0.84 (0.83-0.85) |
| `final` | 60 | 2 | 2.00M (1.64M-2.35M) | 76.2k (68.9k-83.5k) | 8.6 (7.3-9.8) | 5 | 1.79 (1.41-2.18) |

### Cost: all jobs

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 411.0k (386.6k-435.3k) | 15.4k (14.9k-16.0k) | 1.5 (1.4-1.6) | 0 | 0.40 (0.40-0.41) |
| `c1-skills` | 60 | 2 | 816.4k (766.0k-866.9k) | 37.7k (34.3k-41.1k) | 3.9 (3.3-4.4) | 0.5 (0-1) | 0.74 (0.70-0.78) |
| `final` | 10 | 2 | 1.27M (1.10M-1.43M) | 34.1k (33.2k-35.0k) | 3.7 (3.6-3.8) | 3.5 (3-4) | 0.84 (0.83-0.85) |
| `final` | 60 | 2 | 2.00M (1.64M-2.35M) | 76.2k (68.9k-83.5k) | 8.6 (7.3-9.8) | 5 | 1.79 (1.41-2.18) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
