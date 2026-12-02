# Plan: Lesson for O3, context and memory in an agent

Requested: 10 minutes. Total words: 1,500 (150 x 10). Meta tags: p3-minutes 10, p3-objective O3.
Suggested file name: `lessons/0001-context-and-memory.html` (the `lessons/` folder is empty; take the next free number).

## The numbers

- Total words: 1,500. The section budgets below add up to 1,500.
- Reading time: 10.0 minutes. Practice time: 2.5 minutes. Quiz time: 4.0 minutes (4 items).
- Total for the learner: 16.5 minutes against 10 requested = 1.65 times.
- This is above the 1.4 limit (14 minutes). I cut the concept sections from three to two and kept the 1,500 words. The total is still high because the quiz alone takes 4 minutes. I cannot cut more without dropping the worked task or the "labeled nuances" rhythm. The words stay at 1,500 so the length check passes.
- Reduction I took: the warm-up has one recall question, not two. The sessions section and the retrieval section are merged into one section.

## Source note

Primary: Anthropic, "Effective context engineering for AI agents" (finite context, context rot, structured note-taking, just-in-time retrieval). Second: Claude Platform docs, "Context windows" (what counts toward the window, growth each turn, context rot). Both are in `RESOURCES.md`. The writer must open them and check each claim before citing it. Cite right after each claim.

## Opening (150 words)

- Reading 1.0 min. Practice 0.5 min (one warm-up recall question, answer on demand). Total 1.5 min.
- Title and time. The win: "By the end of this lesson you can say what is in the assistant's context at each step, what is lost between sessions, and where each kind of information should live: context, notes file, or retrieval."
- Mission link (two sentences): the assistant must answer from long machine manuals and remember each student's training status, on a small budget. Cost per request depends on what goes into the context.
- Motivation first, as `PREFERENCES.md` asks: one sentence on the problem. A manual has hundreds of pages and a student returns next week. The assistant cannot read everything every time and does not remember by itself.
- Warm-up recall (from learning record 0002), one question, revealed on demand: "In the agent loop, who runs the tool: the model or the program? Is each step one model call?" Answer: the program runs the tool; each step is a separate model call. (Quiz 0001 has not been graded, so this is still open.) Do not reuse this as a quiz item.

## Section 1: The context window (400 words)

- One idea: the context window is everything the model reads for one step, it is limited, and every step sends all of it again.
- Reading 2.7 min. Practice 0.5 min. Total 3.2 min.
- Define "token" (a small piece of text, about three-quarters of a word) and "context window" (the most tokens the model can read in one call) in simple words, one at a time. Say what they limit: how much the model sees in one step, and how much you pay, because cost counts tokens in and out.
- Concrete example (everyday): a student asks "Can I use the laser cutter on Friday?" Show the context at step 1: instructions, tool list, question. At step 2: all of that plus the calendar tool call and its result. At step 3: all of that plus the booking result. Use the same question in every step. Show token counts with round numbers (for example 800, 1,100, 1,500) and say the program sends the whole list again at each step.
- Analogy only if it maps part for part: a whiteboard in a meeting room that fits 20 lines. Parts: whiteboard = window; lines = tokens; every new line pushes toward full. It stops working because the model reads the whole board again at every step and is billed for it. If the writer cannot name the parts and numbers in plain words, drop the analogy and keep the laser cutter example.
- Nuances (3):
  - Nuance 1: It grows each step. Tool results stay in the list, so a long manual page stays and is paid for at every later step.
  - Nuance 2: Cost. You pay for tokens in and out on every call, so a long context repeated over five steps costs about five times one read. Say "about" and avoid exact prices.
  - Nuance 3: Context rot. More text is not always better. As the window fills, the model can pick details out less well, so keep only what the next step needs.
- Practice check (MCQ, 0.5 min): the assistant takes four steps and a manual page of 2,000 tokens comes back at step 2. What is true about step 4? Right answer: that page is sent to the model again at step 4 and counts in its cost. Wrong options: the page is dropped after use; only the newest result is sent; the page is paid for once. Four options with equal word counts. Put the right answer in position c.
- Figure 1 (inline SVG, vertical layout): three stacked boxes for steps 1, 2 and 3, each taller than the last, with labeled blocks "instructions and tools", "question", "calendar result", "booking result". Caption: notice that the same blocks are sent again at every step and the box grows.

## Section 2: Outside the window, notes and retrieval (450 words)

- One idea: the model keeps nothing between calls or sessions, so the program must store information outside the context and put the right piece back in when it is needed. Two ways to do it: notes (save a short summary) and retrieval (look up a piece just in time).
- Reading 3.0 min. Practice 0.5 min. Total 3.5 min.
- Motivation, then definition: a new session starts with an empty context. Define "session" (one conversation from start to finish), "notes file" (a small file the program writes and reads back) and "retrieval" (the program finds the few pages that match the question and adds only those to the context).
- Example A, notes: a student finishes laser cutter training on Monday. The assistant writes "Sam: laser cutter training done, 3 Mar" to a notes file. The next week, a new session starts empty, the program reads the line, and the assistant can book Sam. Without the note, it asks again.
- Example B, retrieval: the student asks "What speed do I use for 3 mm acrylic on the laser cutter?" The manual is 300 pages. The program searches the manual, finds the two matching pages, and puts only those in the context. Compare cost: 300 pages every step against 2 pages. Same question in every step.
- Analogy only if it fits: a student reading a textbook for an exam. Notes = a one-page summary card you keep; retrieval = looking up the index and opening the one right page; the context window = the desk space for open pages. Say where it stops: the assistant does not choose to remember; the program must write the note.
- Nuances (3):
  - Nuance 1: Notes must be short and about facts that change or matter later (training status, bookings made). Do not save the whole chat.
  - Nuance 2: Retrieval can pick the wrong page. If the search is poor, the assistant answers from the wrong text, so test it with real questions.
  - Nuance 3: A choice, not a fight. Notes hold what the assistant learned about this student; retrieval holds what is in the manuals; context holds only what this step needs.
- Practice check (MCQ, 0.5 min): which information is best kept in a notes file? Options are about the assistant's own items, for example a student's training status, the full text of a manual, the result of one calendar check this step, a list of all machine names. Right answer: the training status. Put it in position a. Feedback explains each wrong option (manual text = retrieval; one calendar result = context only; machine names = fixed instructions).
- Figure 2 (inline SVG): three boxes "Context (this step)", "Notes file (between sessions)", "Manual store (retrieval)". Arrows from notes and manual store into context, labeled "read at start" and "fetch the matching pages". Caption: notice that only the context goes to the model, and the other two feed it.

## Misconceptions (110 words)

- Reading 0.7 min. Practice 0 min. Total 0.7 min.
- Three, each with why it is tempting and a short example of why it is wrong:
  1. "The model remembers me from last time." Tempting because chat apps seem to. Wrong: a new session is an empty context unless the program loads notes (Section 2).
  2. "A bigger window removes the need for retrieval." Tempting because more room seems safer. Wrong: you pay for every token at every step, and context rot hurts answers (Section 1; source: Anthropic article).
  3. "The model keeps the manual after it reads a page." Wrong: the page stays only while the program keeps sending it in the list (links to the program-runs-the-loop point in learning record 0002).
- Use one warning style (the misconception accent colour). No new kind of practice.

## Worked example and your turn (270 words)

- Reading 1.8 min. Practice 1.0 min (one worked task with faded steps). Total 2.8 min.
- Worked example (about 130 words): sort four items for the makerspace assistant, step by step. The items: (1) "Jo passed the 3D printer safety course", (2) "the 3D printer manual, 200 pages", (3) "Jo asked at step 1 to book Tuesday 2 pm", (4) "the booking calendar result for this step". For each item, ask three questions in order: Does it need to last after this session? Is it too long to send at every step? Does this step need it right now? Answers: (1) notes file; (2) retrieval; (3) context; (4) context only for now, dropped later. Show the reasoning for each in one line.
- Your turn (about 140 words, steps faded): four new items for the laser cutter: "Lee's training expired last month", "the 120-page laser cutter manual", "the question Lee just typed", "the list of open booking slots returned a moment ago". Step 1 is filled in for the first item. Step 2 gives the three questions as a hint for the second. For the third and fourth, only the item is given. Solution on demand. Mark how to tell it is right: each item must have one home and a reason stated with one of the three questions.
- The task is not a quiz item. The quiz needs fresh items (for example, a different machine, a different mix, a cost question).

## Summary (70 words)

- Reading 0.5 min. Total 0.5 min.
- Three to four lines:
  - Context is all text sent for one step, and it is sent again at every step.
  - Tokens limit what fits and set the cost.
  - A new session starts empty, so write short notes and retrieve only the pages needed.
- Prompt: "In your own words, explain to a teammate why the assistant does not just read the whole manual at every step." Answer in two sentences before moving on.

## Go further (50 words)

- Reading 0.3 min. Total 0.3 min.
- Primary source: Anthropic, "Effective context engineering for AI agents".
- Other sources, cited: Claude Platform docs, "Context windows".
- Community (Wisdom): the Claude community page in `RESOURCES.md`, to ask how others handle memory and retrieval. Say that listings may change.
- The page ends here. No note about questions or the quiz.

## What the lesson keeps

- Rhythm in each concept section: explanation, example, labeled nuances (Nuance 1, 2, 3), multiple-choice check.
- Plain words in ASD-STE100 style: short sentences, one new term at a time, each defined where it first appears (token, context window, session, notes file, retrieval).
- Order from `PREFERENCES.md`: motivation, definition, examples, then nuances.
- Tone: friendly and direct. Feedback on practice is blunt about wrong options and gives the reason for each.
- Practice questions have equal-length options, and the right answer sits in a different position each time (c, a, and the task has no position).

## The table

| Part | Words | Reading min | Practice min | Total min |
|---|---|---|---|---|
| Opening and warm-up | 150 | 1.0 | 0.5 | 1.5 |
| Section 1: The context window | 400 | 2.7 | 0.5 | 3.2 |
| Section 2: Outside the window, notes and retrieval | 450 | 3.0 | 0.5 | 3.5 |
| Misconceptions | 110 | 0.7 | 0.0 | 0.7 |
| Worked example and your turn | 270 | 1.8 | 1.0 | 2.8 |
| Summary | 70 | 0.5 | 0.0 | 0.5 |
| Go further | 50 | 0.3 | 0.0 | 0.3 |
| Quiz after the lesson (4 items) | 0 | 0.0 | 4.0 (quiz) | 4.0 |
| Totals | 1,500 | 10.0 | 6.5 (2.5 practice + 4.0 quiz) | 16.5 (1.65 times the 10 requested) |
