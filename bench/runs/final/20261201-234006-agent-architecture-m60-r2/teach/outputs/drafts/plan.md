# Plan: Lesson for O3, context and memory in an agent

Requested length: 60 minutes. Total words: 9,000 (150 x 60). The section budgets sum to 9,000.
Learner: Riley, makerspace assistant, small model budget. Style kept as approved: explanation, example, labeled nuances (Nuance 1, 2, 3), multiple-choice check; ASD-STE100 plain words; one new term at a time, defined where it first appears; no new part, practice type or tone.

Win: Riley can decide, for the makerspace assistant, what stays in context, what is saved between sessions, and how it finds the right manual page, and can justify each choice with a cost reason.

Proposed file: `lessons/0003-context-and-memory.html`, `p3-minutes` = 60, `p3-objective` = O3. The lesson links back to learning records 0001 and 0002 topics (there are no earlier lessons in `lessons/`, so nothing to repeat).

## Numbers

- Reading time = words / 150.
- Practice time: 0.5 min per multiple-choice check (5 checks = 2.5), 1 min for the faded task. Total practice 3.5 min.
- Quiz after the lesson: 5 items = 5 min.
- Learner total = 60.0 reading + 3.5 practice + 5.0 quiz = 68.5 min.
- Requested 60 min. Ratio 68.5 / 60 = 1.14. This is under 1.4, so no section is cut.
- Length check: 9,000 words / 150 = 60 min, inside the 0.6 to 1.5 band (36 to 90).

## Opening (450 words)

- Title, time (60 min), the win in one sentence.
- Link to the mission: the sponsor budget is small, and the assistant must answer from long manuals and remember each student's training status. Success criterion 3 in `MISSION.md`.
- Motivation first (Riley's preference): one story with a number. A student asks the booking question; the agent takes 10 steps; the bill is not 10 steps of text but about 6 times more than the final text size. Teaser only; Section 2 proves it.
- Warm-up recall, answers on demand, from records 0001 and 0002:
  1. In your own words: what does a language model get as input, and what does it give back? (0001: text in, text out; it knows only its training plus the text it is given.)
  2. Trace "Is the laser cutter free on Friday?" through the loop. Who runs the tool, the model or the program, and is each step one model call? (0002: this was the unchecked point. The program runs the tool. Each step is a separate call.)
- The warm-up second question plants the idea Section 2 builds on.
- Opening reading 3.0 min. Practice 0. Total 3.0.

## Section 1: Tokens and the context window (1,150 words)

- One idea: the model reads and writes in tokens, and the context window is the maximum number of tokens it can see in one call.
- Define "token" (a piece of text, often a short word or part of a word; rough rule for English about 4 characters, or 3/4 of a word; the writer must check the rule against the Claude token-counting docs). Then define "context window" (everything the model gets in one call, input and output together, up to a fixed limit; the docs list what counts: system prompt, messages, tool definitions, tool results). One term at a time: tokens first, example, then window.
- Why cost matters here: providers charge per token, and input and output are priced separately. Use made-up round prices clearly labeled "example prices, not real", so Riley learns the arithmetic and not a vendor price list (mission: no product comparison).
- Example (everyday, with numbers): a whiteboard with 40 lines. The teacher can read only what is on the board. A new line pushes the limit nearer; at 40 lines, nothing more fits. Parts: board = window, line = token (roughly), teacher reading only the board = model seeing only its input. Where it stops working: a real window is counted in thousands of tokens, and a line has no fixed size. Second example: the 3-page laser cutter safety sheet is about 1,500 tokens; the whole 300-page laser manual is about 150,000 tokens (writer shows the rough multiplication).
- Nuances (3):
  - Nuance 1: Output tokens count in the window too, not only the input.
  - Nuance 2: Tokens, not words or pages, set the cost; code, numbers and part codes such as "ULT-2000" use more tokens per character than plain prose.
  - Nuance 3: The window has a hard limit, and a bigger one costs more per call when you fill it; a window is a maximum, not a target.
- Figure 1: horizontal bar split into labeled blocks: system prompt, tool definitions, messages, tool results, space left for the answer. Shows what shares the window.
- Practice check 1 (multiple choice): which items count toward the window (e.g. a tool result counts; "only the student's question" is the tempting wrong answer). Four options, equal length, right answer not in first position.
- Reading 7.7, practice 0.5, total 8.2 min.

## Section 2: The window grows with every step (1,250 words)

- One idea: the model keeps nothing between calls, so the program sends the whole conversation again each step; the window and the bill grow with every step.
- Define "stateless" (the model does not store anything from one call to the next). Link to the record 0002 gap: the program runs the tools and builds each call.
- Example: the booking request "Book the laser cutter Friday at 3 pm for 2 hours." Steps: check training status, read the calendar, find a free slot, book, confirm. Show the messages list after each step in a small table (Python list of dicts, which Riley knows), with token counts in round numbers: system prompt 1,500; each step adds 2,000 (a calendar result is large). Over 10 steps, input tokens billed = 1,500 x 10 + 2,000 x (1+2+...+10) = 15,000 + 110,000 = 125,000, while the final context is only 21,500. Riley does the multiplication from a worked line; the writer double-checks the sums.
- Analogy: a phone call with a helper who forgets everything the moment you hang up. Before each call you read the whole earlier notes aloud. Parts: helper = model, hang-up = end of one call, reading the notes aloud = resending the messages, the length of the read-out = input tokens billed. Where it stops: a real provider can cache a repeated start of the input at a lower price. Keep that in Nuance 3, and state only what the Claude docs say.
- Nuances (3):
  - Nuance 1: Cost grows faster than the number of steps (about with the square of the steps when each step adds the same amount), so cutting steps and cutting result size both pay.
  - Nuance 2: Tool results are usually the biggest part, larger than the model's own words.
  - Nuance 3: Prompt caching can lower the price of the repeated start (system prompt, tool definitions); it helps only if the start stays the same, so do not edit the start each step. Writer: verify against the docs and keep the claim small.
- Figure 2: a staircase chart over steps 1 to 10; bars show tokens sent at each step, with a thin line showing what was new at that step. Caption: what is billed is the whole bar, not the thin new part.
- Practice check 2 (multiple choice): a small number problem. Example: if each step adds 1,000 tokens and the start is 0, how many input tokens are billed over 4 steps (1,000 + 2,000 + 3,000 + 4,000 = 10,000)? Distractors: 4,000 (only the last), 7,000 and 16,000 mistakes. Numbers must differ from the quiz.
- Reading 8.3, practice 0.5, total 8.8 min.

## Section 3: What to keep and what to trim inside one run (1,200 words)

- One idea: a bigger window does not mean better answers, so keep in context only what the next step needs, and trim the rest.
- Motivation: the window is full of old tool results; the model gets worse at using it (context rot, "attention budget" in the Anthropic article); and Lost in the Middle shows that facts in the middle of a long input are used less well than facts at the start and end. Define "context rot" in one sentence, then cite both.
- Three tools, one at a time, each with a worked example:
  1. Shrink tool results at the source: the calendar tool returns only Friday's free slots for the laser cutter, not the whole month (a 12,000-token result becomes 300).
  2. Clear old tool results once used: after the slot is chosen, drop the raw calendar list and keep one line, "Free: Fri 3-5 pm".
  3. Compaction: when a long chat nears the limit, ask the model for a summary and start a new window with the summary. Define "compaction" here.
- Example scenario for all three: one student, one long chat about the 3D printer jam, then a booking. Show before and after token counts for a context in a small table.
- Analogy only if it maps: packing for a trip with a 20 kg bag limit. Parts: bag = window, 20 kg = limit, items = tokens, leaving the heavy item at home = trimming a tool result. Where it stops: you cannot unpack and look again unless the tool is called again, so a trimmed item must be one the tool can fetch again. Use this as Nuance 3.
- Nuances (3):
  - Nuance 1: Trimming has a risk; a summary can drop a detail (such as the student's name on the booking), so keep the fixed facts (goal, constraints, IDs) and trim only the bulk.
  - Nuance 2: Order matters; put the most important rules at the start and the current task at the end (from Lost in the Middle).
  - Nuance 3: Trim only what you can fetch again; the raw calendar can be read again by calling the tool again.
- Figure 3: two stacked bars of the same window, before and after trimming, with the same labeled blocks as Figure 1. Caption: same task, fewer tokens.
- Practice check 3 (multiple choice): which item to drop from context after use (the raw 12,000-token calendar result, after the slot is chosen) and which to keep (the student's requested time).
- Reading 8.0, practice 0.5, total 8.5 min.

## Section 4: Memory between sessions (1,150 words)

- One idea: context ends when the session ends, so anything that must last is written to storage outside the model and read back at the next visit.
- Define "session" (one run of the assistant, from a student's first message to the end of the chat) and "memory" (information saved outside the window that the program loads into a later window). State the rule from record 0001: the model knows only training plus its input, so memory is always "the program puts the saved text into the input".
- Example: Riley's training status. Student Sam finishes laser safety training on Monday. On Thursday Sam asks to book the laser cutter. Without memory the assistant asks again, or books a student who has no training. With memory: a small JSON file or SQLite row per student, `{"student_id": "s123", "trained": ["laser", "3d_printer"], "updated": "2026-11-30"}`. Show a tiny Python read and write (about 8 lines) that Riley can read. Two tools: `get_training_status(student_id)` and `save_training_status(...)`.
- A design choice taught by the example: do not put every student's record in context; load only this student's record, a few dozen tokens, by a tool call at the start (just-in-time load; ties to the Anthropic article's note-taking and just-in-time ideas).
- Nuances (3):
  - Nuance 1: Facts the rules depend on, like training status, should come from the system of record (the training database), not from the model's own note or summary; the model can be wrong, a database row is not.
  - Nuance 2: Save little and save in plain, labeled fields; each saved token is paid for every time it is loaded. A note such as "prefers mornings" is cheap; a full chat log is not.
  - Nuance 3: Notes can go stale (a training expires); store a date and decide who may change a record (the program, after a check), and think about privacy for student data. Keep this short; no hosting detail (out of scope).
- Second, smaller example: agent notes file inside one long task (NOTES.md style, from the Anthropic note-taking idea), for when the window is cleared and the agent needs to resume. Keep to a few lines.
- Figure 4: two boxes, "Window (gone at the end of the session)" and "Storage (stays)", with arrows for "load at start" and "save at end"; a student record sits in storage. Caption: the arrows are tool calls run by the program.
- Practice check 4 (multiple choice): which of four facts belong in saved memory (e.g. training status yes; the raw calendar result of this morning no).
- Reading 7.7, practice 0.5, total 8.2 min.

## Section 5: Retrieval, finding the right manual page (1,350 words)

- One idea: do not put the whole manual in context; split it into chunks, search them, and put in only the few best chunks.
- Motivation with numbers from Section 1: a 300-page laser manual is about 150,000 tokens; pasting it in every call is over the budget and, by Lost in the Middle, hides the answer. Link back to the cost sum in Section 2.
- Define in order, one term at a time: "chunk" (a piece of the manual, for example one section of about 300 tokens); "retrieval" (finding the chunks that fit a question and adding only them to the context); then two search kinds: "keyword search" (match the words; BM25 is the common method, name it once) and "embedding search" (each chunk is turned into a list of numbers that stands for its meaning, and search finds the nearest meaning; no math, no training, per `MISSION.md` out of scope).
- Example (everyday first): finding a recipe in a big cookbook. The index at the back (keyword) finds "braise" but not "cook slowly in liquid"; asking a friend who knows the book (meaning) finds the second. Parts: index = keyword search, friend = embedding search, page = chunk. Stops working: the friend is not always right and costs a computation per chunk, unlike an index lookup.
- Then the makerspace example: question "Why does the laser show error E-47?" Keyword search finds the chunk with "E-47"; embedding search might miss the code. Question "The cut will not go all the way through" has no word "focus" in it; embedding search finds the chunk about focal distance; keyword search misses it. Show a table of the two questions and which search finds the chunk.
- Nuances (3):
  - Nuance 1: Use both and merge the results (the contextual retrieval post reports better results from combining embeddings with BM25); for a student project, start with keyword search, since it needs no extra service, and add embeddings if misses show up. Writer: state the figure from the post only if verified when read.
  - Nuance 2: A chunk without its place loses meaning ("Set the dial to 3" of which machine?); add a short line to each chunk saying which machine and section it is from (contextual retrieval idea).
  - Nuance 3: Just-in-time versus up-front: the agent can keep only light handles (machine name, section titles) and fetch a chunk with a tool when needed (Anthropic article); this costs extra steps, which Section 2 shows are not free. Give the choice: a small, stable manual set can use a simple search tool.
- Figure 5: a pipeline drawn vertically: manual, split into chunks, index (once, before any question), question, search, top 3 chunks, into context, answer. Caption: the index is built once; each question costs only the top chunks.
- Practice check 5 (multiple choice): which search suits a query with an exact error code, and why (keyword), with a plausible meaning-search distractor.
- Reading 9.0, practice 0.5, total 9.5 min.

## Misconceptions (550 words)

Where each one is named, one short block each, with why it tempts and a tiny example showing it is wrong. Warning color, one block per item.

1. "The model remembers the earlier chat." Tempting because chat apps feel continuous. Wrong: each call is separate; the program resends the messages (Sections 1 and 2; the record 0002 gap).
2. "A bigger window removes the need to choose what to keep." Tempting because more room seems safe. Wrong: cost grows with each resent token, and long inputs hurt use of facts in the middle (Lost in the Middle, context rot).
3. "Memory means the model learns from the chat." Tempting because people say "it learned my name". Wrong: the weights do not change (record 0001: knowledge is training plus input); memory is saved text that the program reloads. Training is out of scope.
4. "Embedding search always beats keyword search." Tempting because "meaning" sounds smarter. Wrong for exact codes such as E-47 (Section 5).
5. "The model's summary is a safe record of training status." Wrong for anything a rule depends on; use the database (Section 4, Nuance 1).

- Reading 3.7, practice 0, total 3.7 min.

## Worked example: design the makerspace assistant on one page (850 words)

- Task: decide context, saved memory, and retrieval for one real request, with a cost estimate, steps shown in full. Request: "Sam asks how to fix a laser cut that will not go through, then books the laser for Friday 3 pm."
- Steps, each with a short reason and a number:
  1. List what is in the window at the start: system prompt (1,500), tool definitions (3 tools plus get/save status, 800), the question (50).
  2. Load Sam's training record by tool (about 60 tokens). Decision: save training status outside; do not keep all students.
  3. Retrieve manual chunks: top 3 chunks of 300 tokens (900), not the 150,000-token manual.
  4. Read the calendar with a result limited to Friday (300 tokens, not 12,000).
  5. Book, then drop the raw calendar result and keep one line.
  6. Save: update the record only if the training status changed; save a one-line note "booked laser Fri 3 pm" if a feature needs it.
  7. Compare costs: naive design (full manual and full calendar every step, 6 steps) versus the planned design, in input tokens and, at the labeled example price, in money. Show the ratio.
- Close with a three-line decision table: item, where it lives (window, storage, retrieval index), cost reason.
- Reading 5.7, practice 0 (the learner reads it), total 5.7 min.

## Practice task with faded steps (600 words)

- A new case with the same shape: a second tool, the wood shop, with a 120-page table saw manual and a "safety quiz passed" status. Request: "Can I use the table saw Saturday, and what is the blade height for 3/4 inch plywood?"
- Faded steps: Step 1 completed for the learner (list the window parts). Step 2 half complete (the learner fills in the saved record and where it is loaded). Step 3 to 5 blank with prompts: pick the retrieval kind and justify; limit the calendar result; estimate input tokens for 5 steps. Last line asks for the cost reason in one sentence.
- Solution on demand, with the reasoning for each step.
- Reading 4.0, practice 1.0 (one worked task), total 5.0 min.

## Summary (200 words)

- Four to five lines: the window is the limit and the bill; the program resends everything each step; keep and trim what the next step needs; save what must last outside the window; retrieve only the best chunks.
- Prompt: in your own words, explain to a teammate why the assistant does not keep every student's record or the whole manual in context. (Not a quiz question and not a hint at any quiz answer.)
- Reading 1.3, practice 0, total 1.3 min.

## Go further (250 words)

- Primary source: Anthropic, "Effective context engineering for AI agents" (read it first; one sentence on why).
- Cited: Claude "Context windows" docs; "Introducing Contextual Retrieval"; Liu et al., "Lost in the Middle" (TACL 2024); Claude "Token counting" docs (to measure the assistant's own prompts).
- Community for testing the skill: r/ClaudeAI (via the described link in `RESOURCES.md`), with the note that quality varies, so check claims against the docs.
- Link only URLs already in `RESOURCES.md`. The page ends here, with no mention of a quiz or of chat.
- Note for the writer: the `RESOURCES.md` gap (no student-project cost case study) stays open; do not invent one.
- Reading 1.7, practice 0, total 1.7 min.

## Quiz plan (not part of the lesson page)

Five fresh items after the lesson, none repeated from the practice checks: window contents, resend cost arithmetic with new numbers, what to save between sessions, keyword vs embedding choice, trimming risk.

## Table

| Part | Words | Reading min | Practice min | Total min |
|---|---|---|---|---|
| Opening and warm-up | 450 | 3.0 | 0.0 | 3.0 |
| Section 1: Tokens and the window | 1,150 | 7.7 | 0.5 | 8.2 |
| Section 2: The window grows each step | 1,250 | 8.3 | 0.5 | 8.8 |
| Section 3: Keep and trim in one run | 1,200 | 8.0 | 0.5 | 8.5 |
| Section 4: Memory between sessions | 1,150 | 7.7 | 0.5 | 8.2 |
| Section 5: Retrieval of manual pages | 1,350 | 9.0 | 0.5 | 9.5 |
| Misconceptions | 550 | 3.7 | 0.0 | 3.7 |
| Worked example | 850 | 5.7 | 0.0 | 5.7 |
| Faded practice task | 600 | 4.0 | 1.0 | 5.0 |
| Summary | 200 | 1.3 | 0.0 | 1.3 |
| Go further | 250 | 1.7 | 0.0 | 1.7 |
| Quiz after the lesson (5 items) | 0 | 0.0 | 5.0 | 5.0 |
| Totals | 9,000 | 60.0 | 8.5 | 68.5 |

Total for the learner: 68.5 min against 60 requested (1.14 times, under the 1.4 limit). Per-row reading values are rounded to one decimal; the exact total is 60.0.
