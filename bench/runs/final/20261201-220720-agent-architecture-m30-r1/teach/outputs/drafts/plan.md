# Plan: lesson for O3, context and memory in an agent

Planned length: 30 minutes. Total words: 4,500 (150 words x 30). Sections: 4 teaching sections, plus opening, misconceptions, worked example, summary and go further.
Time for the learner: 39.0 minutes (30.0 reading + 4.0 practice + 5.0 quiz), against 30 requested. The ratio is 1.3, under the 1.4 limit, so no section is cut.

Proposed file: `lessons/0001-context-and-memory.html` (the lead sets the number; `lessons/` is empty or missing). Meta tags: `p3-minutes` 30, `p3-objective` O3.

## Fit to the learner (Riley)

- Starts from learning records 0001 (model turns text into text) and 0002 (agent loop). Not yet checked in 0002: that every step is a separate model call and that the program, not the model, runs the tools. Section 1 builds on both.
- Order in every section: motivation (one or two lines on why it matters for the assistant or the budget), then definition, then several short examples, then "Nuance 1/2/3" with a tiny example each, then one multiple-choice check.
- ASD-STE100 style: short sentences, one new term at a time, defined where it first appears. New terms in order: token, context, context window, context rot, session, memory, retrieval, chunk, just-in-time, memory tool, compaction.
- Examples: everyday, and the makerspace assistant. Five-year-old style example only if a nuance is hard.
- Feedback on checks: blunt for the wrong options, say why each wrong option is wrong, praise only what is right.
- All examples use the assistant's three jobs: answer from manuals, check the booking calendar, book equipment.
- No analogy unless it maps part for part. Planned analogies are in sections 1, 2 and 4. Each one names its parts and says where it stops.
- Gap: `RESOURCES.md` has no source for token counting and price. Teach "cost grows with tokens sent" without prices, and say the next lesson (budget) will count real tokens. Do not cite a price or a token ratio as exact. Say "about three-quarters of an English word, a rough rule".
- Links: no earlier lessons exist. Link learning records only by content (recall questions), not by link.

## Opening (300 words)

- Reading 2.0 min. Practice 1.0 min (two recall questions, 0.5 each, answers on demand). Total 3.0 min.
- Title, "30 minutes", the win: "By the end of this lesson you can decide, for the makerspace assistant, what stays in context, what is saved between sessions, and how it finds the right manual page."
- Link to the mission: the design review, the small model budget, and the success line "decide what the assistant keeps in its context, what it saves between sessions, and how it finds the right page in a long manual".
- Warm-up recall (from records 0001 and 0002), answers revealed on demand:
  1. "Name the four steps of the agent loop for 'Is the laser cutter free on Friday?'" (model asks for action, program runs the calendar tool, result returns, repeat until final answer).
  2. "What does a model know when it writes a reply?" (training plus the text it is given).
- Note for the writer: the recall questions are open recall with a reveal button, not multiple choice. This is the warm-up the shape requires, not a new kind of practice.

## Section 1: The context window and tokens (650 words)

- One idea: each step is a new model call, and the program sends the whole context again every time. This is why context size drives cost and quality.
- Reading 4.3 min. Practice 0.5 min (one MCQ). Total 4.8 min.
- Motivation: the sponsor budget is small, so you need to know what you pay for each step.
- Define in order: token (a small piece of text, often part of a word; rough rule only), context (all the text the model sees in one call: instructions, tool list, conversation, tool results), context window (the most tokens one call can hold).
- Example (analogy, parts named): a clerk who forgets everything after each task. Each step the helper hands the clerk the full folder again.
  - Clerk = model. Folder = context. Helper who adds a page and hands it over again = program. Folder size limit = context window. Paying the clerk per page read = cost per token.
  - Concrete: Step 1 folder 2 pages; the calendar result adds 1 page; step 2 folder is 3 pages, read in full.
  - Stops working where: a clerk could remember; the model cannot at all.
- Second example: the assistant answering "Book the laser cutter Friday at 3". Steps: ask calendar (folder holds question + tools), read calendar (adds slots), book (adds confirmation). Show the tokens sent per step growing. Use made-up round numbers and say they are made up.
- Nuances (3):
  - Nuance 1: Sent again each step, so total cost across a loop grows faster than the answer length. Tiny example: ten steps, each re-reads all earlier steps.
  - Nuance 2: A big tool result stays in every later step. Tiny example: a 40-page manual returned by a tool is re-sent on every step after.
  - Nuance 3: Context rot. A longer context does not mean better use of it; the model finds details less well as the context grows (cite the Anthropic context engineering post). So a window that fits is not a reason to fill it.
- Figure 1: "The same folder, sent again each step". Three boxes (step 1, 2, 3), each box taller than the last, stacked with labeled parts (instructions, question, calendar result, booking). A line for the window limit across the top. Shows that every call re-sends everything and that it grows.
- Practice check (MCQ, 0.5 min): at step 4 of a loop, what does the model see? Options about: only the last tool result; the whole context sent again; only the user question; whatever it saw in step 3 plus nothing new. Options equal length, right answer not first.

## Section 2: What is kept between steps and between sessions (600 words)

- One idea: three places hold information, and each one lasts a different time. The context lasts one session; saved files last across sessions; nothing lives inside the model.
- Reading 4.0 min. Practice 0.5 min. Total 4.5 min.
- Motivation: the assistant must remember a student's training status on the next visit. Context alone cannot do it.
- Define: session (one conversation from the student's first message to the last), and "memory" (any information the program saves outside the context and puts back into a later context).
- Examples (several):
  1. Within a session, step to step: the program keeps the list of messages and tool results and re-sends them. The model keeps nothing. Example: the student says "I'm Sam" at step 1; at step 3 the name is still in the list.
  2. Between sessions: a new session starts with an empty context. Tomorrow Sam asks "Can I use the band saw?" and the assistant does not know Sam took the safety course. Fix: a saved record "Sam: band saw training done, 2 Nov", read at the start of the session.
  3. Everyday: a friend with a notebook. Parts: friend = model; notebook = saved file; the page the friend is reading now = context. Stops where: the notebook is read only if the program loads it.
- Nuances (3):
  - Nuance 1: Context is free to read but costs tokens on every step; a saved file costs nothing until it is loaded.
  - Nuance 2: The model does not learn from a session; its training stays the same. Saved data is data, not learning.
  - Nuance 3: Save only what the next session needs. Training status, yes. Whole chat, no (privacy and cost). Tie to the design-review question of what is stored per student.
- Figure 2: "Three places information lives". Three rows: inside the model (fixed, from training), in context (one session, re-sent each step), saved outside (many sessions, loaded on demand). Labeled with who writes and how long it lasts.
- Practice check (MCQ, 0.5 min): which fact needs to be saved outside the context? Uses a new example, e.g. "student's lab-safety sign-off date" vs "the question typed a minute ago" vs "the result of a calendar call in this session" vs "the system instructions". Options equal length.

## Section 3: Retrieval, finding the right manual page (700 words)

- One idea: the assistant should not put a whole manual in context. It should fetch only the pages that answer the question.
- Reading 4.7 min. Practice 0.5 min. Total 5.2 min.
- Motivation: the manuals are long. A whole manual costs tokens on every step and hides the answer (section 1).
- Define: retrieval (finding the few pieces of text that fit the question, then adding them to context), chunk (a small piece of a manual, such as one section), up-front (retrieve before the model starts), just-in-time (the model asks for a piece during the loop with a search tool).
- Examples:
  1. Book index. "How do I change the laser cutter lens?" The index points to page 12. You read page 12 only.
  2. Up-front: the program searches the manual with the student's question, puts the top three chunks in context, then calls the model. Fast, but the guess may miss.
  3. Just-in-time: the model calls `search_manual("lens change")`, reads titles, then calls `read_page(12)`. More steps, but it can try again (cite the Anthropic context engineering post on just-in-time retrieval and lightweight identifiers).
- Nuances (3):
  - Nuance 1: Chunk size. Too big, the answer is buried; too small, a step is cut from its warning. Example: "Wear goggles" separated from "Open the lid".
  - Nuance 2: Up-front is cheaper when questions are simple and the same kind; just-in-time works better when the answer is hard to guess. Mixed is common.
  - Nuance 3: Retrieval can fail. The wrong page comes back and the model answers from it with confidence (cite the retrieval failure-points paper in `RESOURCES.md`). Example: "lens" returns the camera manual. A check is to show the page name in the answer.
- Figure 3: "Two ways to find the page". Two flow diagrams side by side (vertical on phones). Up-front: question -> search -> chunks -> model. Just-in-time: model -> search tool -> titles -> read tool -> page -> model. Shows when search happens and who decides.
- Practice check (MCQ, 0.5 min): a student asks something strange that the program cannot guess; which approach fits and why. Options equal length; right answer in position c or d.

## Section 4: Notes as memory (700 words)

- One idea: the assistant keeps memory by writing notes to files through a tool and reading them later. It can also shrink a long context by summarizing it.
- Reading 4.7 min. Practice 0.5 min. Total 5.2 min.
- Motivation: gives the assistant the per-student memory from section 2 and keeps a long session from filling the window (section 1).
- Define: memory tool (tools for the model to view, create and edit files in a folder; the program stores and runs them; the model never holds the files itself; cite the Anthropic memory tool docs), compaction (summarizing a context that is nearly full and starting again with the summary; cite the context engineering post).
- Examples:
  1. Notes across sessions: end of Sam's visit, the model calls the tool to write `students/sam.md`: "band saw training done; prefers mornings". Next visit the start of the loop reads that file first.
  2. Compaction in one long session: 60 steps of booking questions. The program asks the model to summarize (what was booked, what is still open), clears old results, continues with the summary.
  3. Everyday: a mechanic's job card. Parts: card = file; mechanic starting a shift = new session; reading the card first = loading the file. Stops where: the model chooses what to write, so it can miss things or write wrong ones.
- Nuances (3):
  - Nuance 1: Compaction loses detail. Keep decisions and open items; drop raw tool results (cite the context management blog on clearing stale tool results).
  - Nuance 2: Notes can be wrong or old. Example: "Sam trained" is true, but "Friday booked" may be cancelled. Store facts that stay true; check the calendar for the rest.
  - Nuance 3: Notes sit in files the program controls: check what the model may write, and never store secrets or more than needed (the memory tool docs on security).
- No figure here (the idea is covered by figure 2). If words run short, the writer may add a small before/after box for compaction; this is optional.
- Practice check (MCQ, 0.5 min): after compaction, which item to keep in the summary. Options equal length, right answer not first or last.

## Misconceptions the lesson names (350 words)

- Reading 2.3 min. Practice 0 min. Total 2.3 min. No check here; each one is shown wrong with an example. No M ids exist in the workspace files, so the plan gives none; the lead assigns ids if the quiz needs them.
- Source: NOTES.md ("has heard the words but cannot say what they limit"), records 0001 and 0002 (open item: each step is a separate call), and the Anthropic posts.
- 1. "The model remembers what it saw earlier in the session." Tempting because chat feels continuous. Wrong: the program re-sends the context; nothing is stored in the model. Example: drop the calendar result from the list and the model cannot know it.
- 2. "A bigger context window means I can put the whole manual in." Tempting because it fits. Wrong: cost per step and context rot. Example: 40-page manual re-sent on 10 steps.
- 3. "Memory means the model learns from the conversation." Tempting because people say "it learned my name". Wrong: training does not change; the program saved a note. Example: delete the file and the "memory" is gone.
- 4. "Retrieval means the model reads the whole manual and finds the answer itself." Wrong: a search step picks chunks first, and a bad pick gives a confident wrong answer.

## Worked example, then practice with faded steps (700 words)

- Reading 4.7 min. Practice 1.0 min (one faded task). Total 5.7 min.
- Task for both: design the context, memory and retrieval for the request "Sam wants to cut acrylic on the laser cutter on Friday afternoon." Uses the assistant's three jobs.
- Worked example (about 400 words), five steps, each short:
  1. List what the context holds at the start: instructions, tool list (search_manual, read_page, check_calendar, book, memory), student note loaded from `students/sam.md`.
  2. Decide the retrieval: just-in-time. The model searches "acrylic laser settings", reads the one page. Say why: settings depend on thickness, hard to guess.
  3. Decide what stays in context during the session: the page text and calendar result, until used.
  4. Decide what is saved at the end: "Sam: laser cutter training done; booked Friday 2 pm". Say what is not saved: manual text, full chat.
  5. Check cost and risk: rough context at each step; one failure case (wrong page) and the guard (name the page in the answer).
- Faded task (about 300 words, 1.0 min): same assistant, a new student request "Is the 3D printer free tomorrow, and how do I load filament?". Step 1 is done for the learner; steps 2 and 3 have blanks to fill ("Retrieval type: ___ because ___"; "Stays in context: ___"); steps 4 and 5 have only the prompt. Solution on demand. This is the lesson's one task with faded steps, the same shape as the worked example.
- The task is not a quiz item. The quiz uses different machines and requests.

## Summary and Go further (500 words)

- Reading 3.3 min. Practice 0 min. Total 3.3 min.
- Summary (about 250 words): four to five lines: (1) each step re-sends the whole context, so size costs money and hurts quality; (2) context lasts one session, notes last between sessions, the model keeps nothing; (3) retrieve only the pages needed, up-front or just-in-time; (4) notes and compaction keep the context small. Then a prompt: "In your own words, say what the assistant keeps in context, what it saves, and how it finds a page. Then reveal the model answer."
- Go further (about 250 words), with links only to URLs already in `RESOURCES.md`:
  - Primary: "Effective context engineering for AI agents" (Anthropic Engineering), `https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents`.
  - Others: Memory tool docs `https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool`; "Managing context on the Claude Developer Platform" `https://claude.com/blog/context-management`; "Seven Failure Points When Engineering a Retrieval Augmented Generation System" `https://arxiv.org/pdf/2401.05856`.
  - Community: r/LocalLLaMA (`https://www.reddit.com/r/LocalLLaMA/`) to ask how others chunk long manuals; and course staff for design-review critique of what is stored per student.
  - Say what comes next: counting tokens and cost per request (the budget lesson).
- The page ends after "Go further". No note about a quiz or questions.
- The writer must open the sources before citing a claim, and add any new source to `RESOURCES.md`.

## Quiz after the lesson (not part of the lesson page)

- 5 items, 1 minute each, 5.0 min. Fresh questions, never the lesson's checks. Planned coverage: what the model sees at a step (S1); what must be saved between sessions (S2); picking up-front or just-in-time for a new case (S3); what to keep after compaction (S4); a misconception about "memory means learning".
- This is a planning note only; the quiz is written in a later job.

## Table

| Part | Words | Reading min | Practice min | Total min |
|---|---|---|---|---|
| Opening (win, mission, 2 recall questions) | 300 | 2.0 | 1.0 | 3.0 |
| Section 1: context window and tokens | 650 | 4.3 | 0.5 | 4.8 |
| Section 2: kept between steps and sessions | 600 | 4.0 | 0.5 | 4.5 |
| Section 3: retrieval | 700 | 4.7 | 0.5 | 5.2 |
| Section 4: notes as memory | 700 | 4.7 | 0.5 | 5.2 |
| Misconceptions | 350 | 2.3 | 0.0 | 2.3 |
| Worked example and faded task | 700 | 4.7 | 1.0 | 5.7 |
| Summary and Go further | 500 | 3.3 | 0.0 | 3.3 |
| Quiz after the lesson (5 items) | 0 | 0.0 | 5.0 | 5.0 |
| Totals | 4,500 | 30.0 | 9.0 | 39.0 |

The practice column of the quiz row is the quiz time (1 minute per item). Requested: 30 minutes. Total for the learner: 39.0 minutes, 1.3 times the request.
