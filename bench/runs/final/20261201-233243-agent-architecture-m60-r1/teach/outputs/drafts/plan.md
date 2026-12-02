# Plan: lesson 0001 on O3, "Context and memory in an agent" (60 minutes)

Meta for the lesson: `p3-minutes` = 60, `p3-objective` = O3. File: `lessons/0001-context-and-memory.html` (the folder `lessons/` is empty, so this is the first lesson).
No earlier lesson to link to. Link to learning records only in the warm-up wording, not as links.

## The numbers

- Total words: 150 x 60 = **9,000**. The section budgets below sum to 9,000.
- Reading time of a section = words / 150.
- Practice time: 0.5 min per multiple-choice check (7 checks = 3.5 min), 1 min for the faded task (1 min). Warm-up recall is inside the opening reading time and is not counted extra.
- Quiz after the lesson: 5 items x 1 min = 5 min.
- Total for the learner: 60.0 reading + 4.5 practice + 5.0 quiz = **69.5 min** against 60 requested = 1.16x. This is under the 1.4x limit (84 min), so no section is cut.

## Win

Riley can decide, for the makerspace assistant, what stays in context, what is saved between sessions, and how it finds the right manual page, and can give a cost reason for each choice.

## Opening (500 words)

- Title, "60 minutes", the win in one sentence (as above).
- Mission link (2 sentences): the budget is small and cost per request matters; the assistant must read long manuals and remember each student's training status between visits. This lesson gives the design choices behind both.
- Warm-up recall, two questions, answers on demand:
  1. (record 0001) "A chatbot states an outdated fact with confidence. Why?" Answer: its knowledge stops where its training data stops, and it writes plausible text either way.
  2. (record 0002) "Name the steps of one pass of the agent loop for 'Is the laser cutter free on Friday?'" Answer: the model asks for the calendar tool, the program runs it, the result goes back, the model answers. Add that the program runs the tool, and each step is a separate model call (not yet checked in the records; this sets up Section 2).
- Bridge line: the model knows only what it learned plus the text it is given. This lesson is about what text it is given at each step.
- Roadmap: three questions the assistant must answer (what stays, what is saved, how does it find the page).

## Sections

Rhythm for each: motivation (1-2 sentences), definition, example, then "Nuance 1/2/3" list with a tiny example each, then the check. STE style: short sentences, one new term at a time, defined at first use.

### Section 1: The context window and tokens (one idea: the window is a fixed size, measured in tokens, and you pay per token)

- Budget: 900 words. Reading 6.0 min, practice 0.5, total 6.5.
- New terms: token (a piece of text, often a word or part of a word; roughly 3/4 of a word in English as a rule of thumb, say it is approximate), context window (all the text the model can see in one call, input and output together).
- Example: the shared classroom whiteboard with 100 lines. Mapping, named part for part: board = context window; line = token; teacher's rules at the top = system prompt and tool descriptions; student question = user message; the answer written below = model output. Where it stops working: a board is one fixed size you can see; tokens are not lines and word length varies. Concrete numbers: the rules take 20 lines, the question 5, so 75 lines remain for everything else.
- Second example (no analogy): the question "How do I change the blade on the bandsaw?" is about 10 tokens; one manual page of 400 words is about 500 to 600 tokens (flag as a rough estimate).
- Nuances (3):
  - Nuance 1: Input and output share the window; a long answer uses room.
  - Nuance 2: You pay for tokens in and tokens out, and output usually costs more per token than input (say "check the price list of your provider"; do not state a price).
  - Nuance 3: A larger window does not mean the model uses all of it equally well (forward pointer to Section 3).
- Check 1 (multiple choice): which things count toward the context window? Options equal in length. Right answer: the tool descriptions, the question and the answer together. Wrong options: only the question; only what the user typed and the answer; only what is saved to disk.
- Figure 1: a horizontal bar showing the window split into segments (system prompt and tools, history, new tool result, room left for the answer), labelled, with the window limit marked at the right end.
- Source for the claims: Claude docs on context windows (working memory, what counts).

### Section 2: What the loop sends at each step (one idea: history grows and each call resends all of it)

- Budget: 1,000 words. Reading 6.7 min, practice 0.5, total 7.2.
- Motivation: this is where the cost comes from in an agent.
- Definition: the model keeps nothing between calls. At every step the program sends the whole conversation so far: instructions, tools, question, every earlier tool call and result. This list is the "history".
- Example (everyday analogy, with numbers): a friend who forgets everything after each sentence. Each time you want a reply, you hand them the full written transcript. Mapping: friend = model; transcript = history; handing it over = the call; the friend's reply = output. Where it stops: a real friend would remember. Numbers: the transcript is 2,100 words at turn 1 and grows by 1,500 words each turn.
- Worked cost example with the assistant (use "assumed numbers, not real prices"): fixed part (instructions + tools) 2,000 tokens, question 100 tokens, each tool result adds 1,500 tokens. A 5-step request sends 2,100, 3,600, 5,100, 6,600, 8,100 = 25,500 input tokens, not 5 x 2,100 = 10,500. Show the table. Price it at an assumed 3 dollars per million input tokens: about 0.077 dollars per request. Then 200 requests a week: about 15 dollars. Use arithmetic the writer checks before publishing.
- Nuances (3):
  - Nuance 1: Cost grows faster than the number of steps, since each step resends all earlier ones (sum grows about with steps squared).
  - Nuance 2: A big tool result stays in the history for every later step (one 10-page manual dump is paid again on every later call).
  - Nuance 3: The program holds the history, not the model; the program decides what to put in the next call (this is the key to Sections 4 to 7).
- Check 2: "The assistant does 4 steps; the manual page it fetched in step 1 is 1,500 tokens. How many times is that page sent as input?" Right answer: 4 times (steps 1's result is first sent in step 2, so 3 times; the writer must set the question so the count is exact: use "after it is fetched, in how many later calls is it sent" with answer 3 if 4 calls total). Options equal length.
- Figure 2: a stacked-bar diagram of calls 1 to 5, each bar longer than the one before, with the fixed part at the bottom and each new tool result a new layer; caption: "The bar is what the model reads. You pay for the whole bar every time."
- Source: Anthropic article (context as a finite resource), Claude docs (window grows turn by turn).

### Section 3: Context rot and the attention budget (one idea: more text in context can make answers worse, not only dearer)

- Budget: 800 words. Reading 5.3 min, practice 0.5, total 5.8.
- Define: context rot (as the sources describe it: as the number of tokens grows, the model's ability to recall and use information from the context goes down). Attention budget as the source frames it: the model has limited focus to spread over the text. The writer must read the article for the exact wording and only claim what it claims.
- Example (everyday, no forced analogy): looking for one phone number in a 1-page note against a 40-page stack of shopping receipts. Then the assistant: the question is about the laser cutter, but the history holds three bandsaw pages and a drill press page from earlier questions; the model may mix up the settings.
- Nuances (3):
  - Nuance 1: It is gradual, not a cliff; there is no one token count where it breaks.
  - Nuance 2: Old, unrelated results are the worst: they cost money and add noise.
  - Nuance 3: A bigger window gives more room, not more focus; aim for the smallest set of useful text.
- Check 3: "Which change most likely helps a long session where answers get worse?" Right answer: remove old tool results no longer needed. Wrong: buy a bigger window; add more manuals to the first message; ask the model to try harder. Equal length; right answer in position C or D.
- Figure: none (text and the Figure 2 callback are enough).
- Source: Anthropic article.

### Section 4: Compaction and clearing (one idea: when the history gets long, the program can shrink it)

- Budget: 900 words. Reading 6.0 min, practice 0.5, total 6.5.
- Define: compaction (summarise the history so far, then start the next call from the summary), clearing / context editing (drop old tool results from the history and keep the rest). Check the Claude docs for the exact name and behaviour, and describe only that.
- Example (everyday): a team meeting. Ninety minutes of talk become a half-page of minutes; next week you read the minutes, not the recording. Mapping: recording = full history; minutes = summary; next meeting = next call. Where it stops: minutes may drop a detail that mattered later; so keep what the next step needs (the booking id, the student's choice).
- Assistant example: after 5 manual pages are read and the answer is given, the program clears the 5 page results and keeps the question, the answer and the booking.
- Nuances (3):
  - Nuance 1: A summary loses detail; decide what must survive (ids, dates, decisions).
  - Nuance 2: Clearing tool results is the lightest form; the model's own answers stay.
  - Nuance 3: Compaction itself costs one model call; it pays off only when it saves more tokens than it costs over later calls.
- Check 4: "After the assistant books the 3 pm slot, what must the compacted history keep?" Right: the booking id, the machine and the time. Options equal length; right answer not in first position.
- Source: Anthropic article (compaction), Claude docs (compaction, context editing).

### Section 5: Memory between sessions with notes (one idea: to remember across sessions, save facts outside the window and read them back)

- Budget: 900 words. Reading 6.0 min, practice 0.5, total 6.5.
- Motivation: a session ends and the window is gone; the assistant must still know that a student finished the laser cutter training.
- Define: session (one conversation from start to end); memory (information saved outside the window, read back later); notes (small, written facts the agent saves as it works, per the article's "structured note-taking").
- Example (everyday): a shop clerk's index card per customer. Mapping: card = a saved note; reading the card at the counter = loading the note into context; the clerk's head = the context window, emptied every night. Numbers: 300 students, one 60-token record each = 18,000 tokens if all were loaded, versus 60 tokens for the one student who is asking. Where it stops: the clerk chooses what to write; the program must be told what to save.
- Assistant example: save `{"student": "riley", "trained": ["laser cutter"], "pending": ["3D printer, needs safety quiz"]}`; at the start of the next session, load only this student's record.
- Nuances (3):
  - Nuance 1: Load only what this request needs, since everything loaded is paid for on every step.
  - Nuance 2: Save facts and decisions, not whole conversations.
  - Nuance 3: Saved notes can go stale (training expires); store a date and let the program check it.
- Check 5: "Which is best kept as a saved note between sessions?" Right: the student's completed trainings. Wrong: the text of manual page 12; the last answer's wording; the list of tools. (Equal length; the right answer in position B.)
- Figure 3: two boxes, "session 1" and "session 2" (each with a small window), and a "notes store" between them; arrows "save" and "load". Caption: "Only the arrows carry facts from one session to the next."
- Source: Anthropic article (structured note-taking).

### Section 6: Retrieval, chunks and embeddings (one idea: to find the right page, cut the manuals into chunks and search by meaning)

- Budget: 900 words. Reading 6.0 min, practice 0.5, total 6.5.
- Motivation: a manual set of 2,000 pages is about 1 million tokens, which is too much to send at every step and too costly. (Estimate: say "assumed, about 500 tokens a page".)
- Define, one at a time: retrieval (finding the few pieces of text that answer the question and putting only those in context); chunk (a short piece of a document, such as one section of a manual); embedding (a list of numbers that stands for the meaning of a text, so texts with similar meaning get similar numbers). Keep the explanation at the level of "similar meaning, close numbers"; do not teach the math (out of scope).
- Example (everyday): finding a recipe in a cookbook with an index, versus reading the whole book. Then the assistant: the student asks "the cut is burning the edge of my acrylic". No page uses these words. The page titled "Reduce power and raise speed to avoid scorching" has a close embedding, so it is found; a plain word search would miss it. Show a tiny 3-row table of chunks and a "closeness" rating (invented, labelled as an illustration).
- Nuances (3):
  - Nuance 1: Chunk size matters: too big wastes tokens, too small loses the sentence that explains the step (one example each).
  - Nuance 2: Retrieval returns the closest chunks, not always the right ones; send the top 3 and let the model judge.
  - Nuance 3: Keep the source (machine, page) with each chunk, so the answer can cite it.
- Check 6: "A student asks about 'melting edges'. Which finds the page that says 'scorching'?" Right: search by embedding closeness. Wrong: exact word match; sort pages by length; send every page. Equal length; right answer in position A is avoided (use D).
- Figure 4: a pipeline left to right: manual -> chunks -> embeddings (stored) ; question -> embedding -> closest 3 chunks -> context. Caption says what is done once in advance and what is done per question.
- Source gap noted in RESOURCES.md: no beginner source on retrieval was read in full. The writer should read the Anthropic article's retrieval parts and the arXiv survey (2503.10677) abstract and intro for chunk and embedding facts, and cite only what they say. If a stronger source is found, add it to RESOURCES.md.

### Section 7: Up-front or just-in-time (one idea: load context before the work starts, or let the agent fetch it when needed)

- Budget: 900 words. Reading 6.0 min, practice 0.5, total 6.5.
- Define: up-front retrieval (the program fetches likely-relevant chunks before the model starts and puts them in the first call); just-in-time (the model holds small pointers, such as machine names and page ids, and calls a tool to open a page only when needed). The article describes both and a hybrid; quote only what it says.
- Example (everyday): packing for a trip. Up-front = pack everything you might want in the suitcase. Just-in-time = carry a list and buy or fetch things when needed. Mapping: suitcase = first call; list = pointers; the shop trip = a tool call. Where it stops: fetching costs a step (and so a resend of the history).
- Assistant example: up-front = load the laser cutter manual at the start because 80% of questions are about it; just-in-time = keep a list of 12 machines with page titles and let the model call `open_page(machine, page)`.
- Nuances (3):
  - Nuance 1: Up-front is faster (one call) but pays for text that may never be used.
  - Nuance 2: Just-in-time pays only for what it opens but adds steps, and each step resends the history (Section 2).
  - Nuance 3: A mix often fits best: a small up-front index, pages on demand.
- Check 7: "Questions are almost all about one machine. Which is the cheaper start?" Right: load that machine's key chunks up front, others on demand. Equal length; right answer in position C.
- Figure: table (not an SVG) comparing the two on first-call size, steps, risk of waste, risk of missing a page.
- Source: Anthropic article.

## Misconceptions the lesson names (500 words, no check)

Each: why it is tempting, then an example that shows it is wrong, in plain words. Use the warning accent.
1. "The model remembers earlier steps by itself." Tempting: chat feels continuous. Wrong: the program resends the history each call (Section 2; the record 0002 follow-up "every step is a separate model call").
2. "A bigger context window solves memory." Tempting: more room sounds like more memory. Wrong: cost rises and context rot makes answers worse; the window empties at session end.
3. "Put every manual in the first message." Tempting: simple. Wrong: 1 million tokens, resent every step.
4. "Notes and the context window are the same thing." Wrong: notes live outside the window and only count once loaded.
5. "Retrieval always finds the right page." Wrong: it finds the closest chunks; the model must still check them.
Sources behind these: NOTES.md ("heard the words but cannot say what they limit"), records 0001 and 0002, and the two articles. No grades exist yet (quiz 0001 is ungraded), so name that no grade-based misconception is available.

## Worked example, then faded practice (1,000 words). Reading 6.7 min, practice 1.0, total 7.7

- Scenario used in every step: "A student asks the assistant: 'Can I use the laser cutter on Saturday, and how do I set it up for 3 mm acrylic?'" Name the scenario in the example title.
- Worked example (about 550 words), five steps shown in full: (1) list what the assistant needs to know; (2) decide what is in context at the start (instructions, tools, the student's note of 60 tokens); (3) decide how the setup page is found (retrieval of top 3 chunks of the laser manual, about 1,500 tokens); (4) decide what is saved after (the booking and the training status); (5) check the cost: count the input tokens for the 4 calls with the Section 2 method and compare with loading the full manual. Each step names its cost reason.
- Faded practice (about 450 words, a task with 3 to 4 steps, solution on demand): a new request, "Book the 3D printer for Tuesday; I did the safety quiz last week." Step 1 is given as a model for the first decision; steps 2 to 4 fade (fill in what stays in context; what is saved; how the page is found; then compute the tokens). The solution shows the answers with the cost reason. This is the win task.

## Summary (400 words). Reading 2.7 min

- Four to five lines: tokens and window; resend and cost; rot, compaction and clearing; notes between sessions; retrieval and up-front vs just-in-time.
- One decision table for the assistant: what stays in context, what is saved, how a page is found, each with its cost reason (a recap, not new content).
- Prompt: "In your own words, explain to a teammate why the assistant should not load every manual into every call."

## Go further (300 words). Reading 2.0 min

- Primary source: "Effective context engineering for AI agents" (Anthropic Engineering), https://anthropic.com/engineering/effective-context-engineering-for-ai-agents.
- Others, cited in the lesson: Claude docs "Context windows", https://platform.claude.com/docs/en/build-with-claude/context-windows; the survey on retrieval-augmented generation (arXiv 2503.10677), only if the writer reads it and cites it in the lesson.
- Community: the Hacker News discussion of the article, https://news.ycombinator.com/item?id=45418251, plus the team's design review and course instructors. Say Riley can test the design by asking: "What does it cost for one request?"
- Link only URLs already in RESOURCES.md or opened in the writing session. The page ends after this part, with no mention of a quiz.
- Add to RESOURCES.md any new source read.

## Notes for the writer

- I could not open the sources here; the writer must read both articles before writing and match wording on context rot, compaction, context editing, note-taking and just-in-time retrieval.
- All token and price figures are assumed illustration numbers, labelled as such. Check the arithmetic before publishing.
- Practice checks are not quiz items. The quiz (5 items) should use fresh cases, such as a different machine, and not repeat Checks 1 to 7.
- The cheat sheet: one page on "What stays, what is saved, how it is found" would help (optional, outside this plan's word count).
- Next lesson: workflows versus agents, and tool descriptions.

## Table

| Part | Words | Reading min | Practice min | Total min |
|---|---:|---:|---:|---:|
| Opening and warm-up | 500 | 3.3 | 0 | 3.3 |
| S1 Context window and tokens | 900 | 6.0 | 0.5 | 6.5 |
| S2 What the loop sends each step | 1,000 | 6.7 | 0.5 | 7.2 |
| S3 Context rot | 800 | 5.3 | 0.5 | 5.8 |
| S4 Compaction and clearing | 900 | 6.0 | 0.5 | 6.5 |
| S5 Notes between sessions | 900 | 6.0 | 0.5 | 6.5 |
| S6 Retrieval, chunks, embeddings | 900 | 6.0 | 0.5 | 6.5 |
| S7 Up-front or just-in-time | 900 | 6.0 | 0.5 | 6.5 |
| Misconceptions | 500 | 3.3 | 0 | 3.3 |
| Worked example and faded practice | 1,000 | 6.7 | 1.0 | 7.7 |
| Summary | 400 | 2.7 | 0 | 2.7 |
| Go further | 300 | 2.0 | 0 | 2.0 |
| Quiz after the lesson (5 items) | 0 | 0 | 5.0 | 5.0 |
| **Totals** | **9,000** | **60.0** | **9.5** | **69.5** |

Requested 60 min; learner total 69.5 min (1.16x). Word estimate 9,000 / 150 = 60 min.
