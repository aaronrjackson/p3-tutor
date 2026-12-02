# Plan: Lesson for O3, context and memory in an agent

Objective O3: Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory.
Requested length: 30 minutes. Total words: 4,500 (150 words x 30).
Four core sections. Time for the learner: 39.0 minutes against 30 requested (ratio 1.3, under the 1.4 limit).

**Win:** Given a makerspace request, Riley decides what stays in context, what is saved between sessions as notes, and what is retrieved from the manuals, and says why.

**Style kept:** one idea per section. Rhythm: explanation, example, labeled nuances ("Nuance 1", "Nuance 2", "Nuance 3"), multiple-choice check. Motivation first, then definition, then several examples, then nuances. ASD-STE100 short sentences. One new term at a time, defined where it first appears. Everyday examples. No new part, no new kind of practice, no change of tone.

**Builds on:** lessons/ is empty, so no earlier lesson to link. Build on learning records 0001 (model sees only training plus the text it is given) and 0002 (the agent loop). Quiz 0001 is not graded yet, so the warm-up also rechecks the two points record 0002 flags as unchecked.

**Terms, in order, one at a time:** token (short, only what the window counts), context window, context, context rot, memory (state kept outside the model), notes, retrieval, chunk, keyword search, embedding, just-in-time retrieval.

---

## Opening (350 words)

Reading 2.3 min. Practice 1.0 min (two recall questions, 0.5 each). Total 3.3 min.

- **Title and time:** "What the assistant sees and what it remembers", 30 minutes.
- **The win:** one sentence, as above.
- **Link to the mission:** MISSION.md success line "decide what the assistant keeps in its context, what it saves between sessions, and how it finds the right page in a long manual", and the small model budget. Two sentences on motivation: the assistant must answer from long manuals and know each student's training status, and every extra word it reads costs money.
- **Warm-up recall, answers revealed on demand (from records 0001 and 0002):**
  1. Name the four steps of the agent loop for "Is the laser cutter free on Friday?" Who runs the calendar tool, the model or the program? (Record 0002: the program runs it. Flagged as unchecked.)
  2. A chatbot states an outdated fact with confidence. What does the model know, besides its training? (Record 0001: only the text it is given. This sets up the whole lesson.)
- **Bridge sentence:** "The model knows only what is in the text it is given. This lesson is about who decides what that text holds."
- **Roadmap:** one line, three questions: what stays, what is saved, what is fetched.

---

## Section 1: The context window grows at every step (650 words)

Reading 4.3 min. Practice 0.5 min (1 multiple-choice). Total 4.8 min.

- **One idea:** At each step the model reads everything in its context window, so the window grows and every step costs more than the last.
- **Motivation (about 70 words):** the sponsor pays for what the model reads, not only what it writes. A long chat with many tool calls gets expensive and, later, worse.
- **Definitions (about 150 words):**
  - Token: a small piece of text, often part of a word. The window counts tokens.
  - Context window: the most text, counted in tokens, that the model can read in one call.
  - Context: the text actually sent in this call (instructions, tool list, question, earlier steps, tool results).
  - Each step is a separate model call. The program sends the whole context again every time (ties to record 0002 point on separate calls).
- **Concrete example (about 180 words):** "Is the laser cutter free on Friday, and can I book 3 pm?" Trace the context across four steps with rough token counts (for example 800, then 1,000 after the calendar result, then 3,500 after a manual page, then 3,700 after the booking). Show that the same instructions are paid for again each step. Use round numbers and say they are examples.
- **Analogy, part for part:** a whiteboard in the makerspace that holds 20 lines. Board = context window. Line = token (roughly, a unit). Each step writes more lines (the question, the tool result, the answer). The model re-reads the whole board before it writes anything. Where it stops working: a person does not re-read the board each time, and a real window holds thousands of tokens, not 20 lines. The plan keeps this only if the lesson states both limits.
- **Nuances (3):**
  - Nuance 1: Cost grows with the size of the context sent at each step, so a long run costs much more than its last message suggests. Check the exact pricing wording in the Claude context-windows docs.
  - Nuance 2: Context rot. More text can make the model worse at using any one fact in it. Say "attention gets spread thin" only as the source states it (Anthropic context-engineering article, the context rot part).
  - Nuance 3: A full window has a hard limit. Say what happens when it fills, as the context-windows docs state it, and do not guess.
- **Practice check (MC, 0.5 min):** the agent has made five tool calls. Which text does the model read at step six? Options of equal length. One right (the whole context so far, including the earlier results). Wrong options: only the last result; only the question and the last result; nothing from before because each call starts new. Feedback explains each.
- **Figure 1:** bar chart of context size at steps 1 to 4, stacked by part (instructions, question, tool results, answers). It shows that the instruction block stays the same and tool results make most of the growth. Caption: "Notice which part grows."

---

## Section 2: What is kept between steps, and what between sessions (600 words)

Reading 4.0 min. Practice 0.5 min. Total 4.5 min.

- **One idea:** The model itself keeps nothing. The program keeps the context within a run (between steps). Anything that must last to the next visit (between sessions) must be saved outside, by the program.
- **Motivation (about 60 words):** Riley asked for the assistant to know a student's training status next week. A new session starts with an empty context.
- **Definitions (about 120 words):**
  - Step: one model call inside one run.
  - Session: one visit, from the student's first message to the end of the chat.
  - Memory: information the program saves outside the model and can put back into context later. Define the word here in this narrow sense, then use it the same way after.
- **Concrete examples (several, about 200 words):**
  1. Between steps: the calendar result from step 2 is still there at step 3 because the program put it in the list of messages (a Python list of dicts, which Riley knows).
  2. Between sessions: Maya books the laser cutter on Monday. On Thursday she opens a new chat. The context is empty. She must say who she is again unless the program loads her saved record.
  3. A short code sketch (about 8 lines): `messages` list grows in a loop. At the end of the session the list is discarded. Keep it plain Python; do not call a real model API (Riley has never called one).
- **Analogy, part for part:** a front-desk worker at a shift. Desk scratch pad = context (thrown away at shift end). Locked binder = saved memory. Worker = model. Where it stops working: the model has no habit of writing in the binder; the program has to do it and has to fetch it.
- **Nuances (3):**
  - Nuance 1: "The model remembers" is only a way of speaking. The program re-sends text.
  - Nuance 2: Not everything in a session is worth saving (the tool results for one booking check).
  - Nuance 3: Saved memory only helps if it is loaded back into the context, and loaded text costs tokens again.
- **Practice check (MC):** a student chats Monday and opens a new chat Thursday. What does the assistant know with no saved data? Right answer: only its instructions and the new message. Equal-length distractors: Monday's chat; her name only; her bookings only.
- **Figure 2:** two lanes. Top lane "inside one session": steps 1 to 4 with a growing box. Bottom lane "between sessions": a saved-notes box with arrows out from the end of session 1 and in at the start of session 2. It shows that only the saved box crosses the gap.

---

## Section 3: Notes as memory (650 words)

Reading 4.3 min. Practice 0.5 min. Total 4.8 min.

- **One idea:** Notes are short, saved facts that the assistant writes down on purpose and reads back later. They are the simplest memory.
- **Motivation (about 70 words):** to book the laser cutter, the assistant must know whether the student passed laser training. Asking every visit wastes time and tokens.
- **Definition (about 100 words):** notes: small structured records the program saves outside the context (a JSON file or database row) and loads when needed. Link to Riley's JSON skill.
- **Concrete example, student training status (about 230 words):** a JSON record: `{"student": "maya", "trained": ["laser_cutter", "3d_printer"], "pending": ["vinyl_cutter"], "prefers": "morning"}`. Trace three moments: (1) at session start, the program loads the record and puts about 40 tokens in context; (2) in the session, Maya finishes vinyl training and the assistant calls a `save_note` tool; (3) next week, the record is loaded and the assistant books the vinyl cutter without asking again. Compare with putting her whole chat history in context (hundreds or thousands of tokens).
- **Link to the source:** Anthropic article, structured note-taking (notes kept outside the window and pulled back in later). Quote no more than a short phrase.
- **Nuances (3):**
  - Nuance 1: Save facts, not transcripts. A short note is cheap to reload.
  - Nuance 2: Notes can go stale. A training that expires needs a date in the note, and the program must check it. For safety facts, the official training system should be the source of truth, and the note only a copy. Flag this as a design point for the review.
  - Nuance 3: Decide who writes notes: the model through a tool, or the program on fixed events. Writing by the program is more predictable and costs less. Mention that compaction (a summary of a long context that replaces it) is a related idea and the next lesson on cost may use it; state it in one line only.
- **Practice check (MC):** which item is best saved as a note? Right answer: "Maya passed laser training on 3 March." Distractors of equal length: the full text of the laser manual; the tool results from today's calendar check; Maya's thanks at the end of the chat. Feedback: the manual is better retrieved; the calendar result goes stale in minutes; thanks has no later use.
- **Figure:** none. The JSON block does the job.

---

## Section 4: Retrieval, finding the right page in a long manual (800 words)

Reading 5.3 min. Practice 0.5 min. Total 5.8 min.

- **One idea:** Do not put the whole manual in context. Split it, search it, and put only the best few pieces in context for this question.
- **Motivation (about 80 words):** the laser cutter manual may run to hundreds of pages. Sending it at every step is slow, costs a lot, and risks context rot. Most questions need one paragraph.
- **Definitions, one at a time (about 200 words):**
  - Retrieval: finding the pieces of stored text that fit this question and putting them into context.
  - Chunk: a piece of a document, for example one section of a manual of a few hundred words.
  - Keyword search: finds chunks that contain the words of the question. State that the best-known method is BM25 only if the Contextual Retrieval article says so (it does name BM25). Plain word match.
  - Embedding: a list of numbers that stands for the meaning of a chunk. Chunks with close meaning get close numbers. Search by meaning, not by exact words. Keep it to this level, since the math is out of scope.
  - Just-in-time retrieval: the assistant keeps light pointers (file names, section titles) and fetches the page with a tool only when it needs it (Anthropic context-engineering article).
- **Concrete examples (several, about 230 words):**
  1. Question "What power setting do I use for 3 mm acrylic?" Keyword search finds the chunk with "acrylic" and "3 mm". Works well.
  2. Question "Why does my cut not go all the way through?" The manual says "insufficient penetration, reduce speed". There are no shared words. Keyword search misses it. Embedding search finds it by meaning.
  3. Question "Error E-204". An exact code. Keyword search wins. Embeddings may blur codes.
  4. Result: use both (hybrid search), and the assistant gets three chunks (about 600 tokens) in context in place of 300 pages.
- **Analogy, part for part:** the index at the back of a printed manual and a helpful colleague. Index = keyword search (look up the exact word). Colleague who knows the shop = embedding search (understands "does not cut through"). Where it stops: a colleague does not make numbers, and an index is not a ranked list.
- **Nuances (3):**
  - Nuance 1: Chunking cuts context away. A chunk that says "set it to 40%" may not say which machine. Contextual Retrieval adds a short line of context to each chunk. Report the gain only as "vendor-reported" and give the number as the article gives it, after reading it.
  - Nuance 2: Retrieval can fetch the wrong chunk. The assistant must show the manual page it used so the student can check. Tie to the first-year chatbot habit Riley noted (confident wrong facts).
  - Nuance 3: Up front retrieval (fetch before the model starts) versus just-in-time (the model fetches with a tool). Up front is simple and fast. Just-in-time is more flexible and costs extra steps. For a small budget, begin with up-front retrieval of three chunks. Mark this as a trade-off, not a rule.
- **Practice check (MC):** a student writes "the cut will not go through the wood". The manual says "increase power or reduce speed". Which search is most likely to find it? Right answer: search by meaning (embeddings). Distractors of equal length: search by exact words only; read the whole manual each time; ask the student for the page number.
- **Figure 3:** a pipeline. Manual is cut into chunks, chunks are indexed two ways (keywords and embeddings), the question goes to both, the top three chunks go into context. It shows where the full manual stays (outside) and what enters the context.

---

## Misconceptions the lesson names (400 words)

Reading 2.7 min. Practice 0. Total 2.7 min. Placed after Section 4, where all the ideas exist. Each one: why it is tempting, then a short example showing it is wrong. About 80 words each.

1. **"The model remembers earlier chats."** Tempting because chat apps feel like they remember. Wrong: each call is new; the program re-sends the text (NOTES.md: Riley sees chatbots from outside). Example: Maya's Thursday chat.
2. **"A bigger window removes the need for retrieval and notes."** Tempting because "more room" sounds like "no problem". Wrong: cost grows each step and context rot gets worse with more text (Anthropic article).
3. **"Memory means the model learns."** Tempting because the word is loose. Wrong: the model's weights do not change (record 0001: training is separate). Saved notes are text put back into the context.
4. **"Retrieval means the model reads the whole manual."** Wrong: only a few chunks go in.
5. **"Save everything, just in case."** Wrong: saved text must be loaded again, costs tokens and can be stale.

(Five items at about 80 words each. If the word count runs over, merge items 4 and 2.)

---

## Worked example, then practice with faded steps (750 words)

Reading 5.0 min. Practice 1.0 min (one faded task). Total 6.0 min.

- **Method:** three decisions for each request, in this order. Step A: what is needed only for now (context). Step B: what must last to the next visit (notes). Step C: what is long and looked up (retrieval). Add the reason in one sentence for each.
- **Worked example in full (about 350 words):** request: "Hi, it's Maya. Can I book the laser cutter Friday at 3 pm to cut 3 mm acrylic? What power should I use?"
  - Step A, context: the new message, the instructions, the tool list, today's calendar result for Friday (stale soon, do not save).
  - Step B, notes: load Maya's record (trained on laser, prefers morning). After booking, save the booking id and date. Reason for each.
  - Step C, retrieval: the acrylic power setting is in the laser manual. Retrieve two or three chunks with "3 mm acrylic". Do not put the manual in context. Reason.
  - Estimate: roughly how many tokens go in context (an example number) against sending the whole manual. State the numbers as examples.
  - Say the answer with the page it used.
- **Faded practice task (about 350 words, 1 min):** request: "Hi, it's Sam. Can I use the vinyl cutter tomorrow? What blade depth for thick vinyl? Next time, remind me I like morning slots."
  - Step A is filled in as a model (context: message, instructions, tomorrow's calendar result).
  - Step B is half filled: Riley names what to save (the morning preference) and what to load (training status for vinyl cutter) and says why.
  - Step C is blank: Riley says what is retrieved, what search suits "blade depth" (keyword or meaning), and why.
  - Solution on demand, with a note on one trap: Sam's vinyl training status may be missing, so the assistant must check the record and not guess.
- This is the one worked-task practice. It is not the quiz, and the five quiz items must use fresh requests (for example a 3D printer or a soldering station).

---

## Summary (200 words)

Reading 1.3 min. Practice 0. Total 1.3 min.

- Four to five lines: (1) the model reads the whole context at each step, and it grows; (2) the model keeps nothing, the program keeps context in a session; (3) notes carry short facts across sessions; (4) retrieval brings only the right chunks from long text; (5) the decision order: now, next visit, look up.
- A prompt: "In your own words, explain to a teammate why the assistant does not put the whole manual in context. Use the word 'chunk'." (A prompt only, no form.)
- Next lesson: one line only, to be set by the tutor (for example workflows versus agents). Do not mention the quiz in the page.

---

## Go further (100 words)

Reading 0.7 min. Practice 0. Total 0.7 min. The page ends here.

- **Primary source:** Anthropic, "Effective context engineering for AI agents", https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- **Cited sources:**
  - Claude Platform docs, "Context windows", https://platform.claude.com/docs/en/build-with-claude/context-windows
  - Anthropic, "Introducing Contextual Retrieval", https://www.anthropic.com/engineering/contextual-retrieval
- **Community:** none chosen in RESOURCES.md. The writer should search for one real community where students can test agent design (for example a forum for building with language models), link only a URL seen in the session, and record it in RESOURCES.md.
- **Writer's reminders:** open and read each source before citing it. Cite after each claim. Add any new source to RESOURCES.md. Link the three sources above inside the sections where they back a claim.

---

## Table of the plan

| Part | Words | Reading min | Practice min | Total min |
|---|---|---|---|---|
| Opening and warm-up (2 recall questions) | 350 | 2.3 | 1.0 | 3.3 |
| Section 1: Context window grows each step (1 MC, Figure 1) | 650 | 4.3 | 0.5 | 4.8 |
| Section 2: Between steps and between sessions (1 MC, Figure 2) | 600 | 4.0 | 0.5 | 4.5 |
| Section 3: Notes as memory (1 MC) | 650 | 4.3 | 0.5 | 4.8 |
| Section 4: Retrieval (1 MC, Figure 3) | 800 | 5.3 | 0.5 | 5.8 |
| Misconceptions | 400 | 2.7 | 0.0 | 2.7 |
| Worked example and faded practice task | 750 | 5.0 | 1.0 | 6.0 |
| Summary | 200 | 1.3 | 0.0 | 1.3 |
| Go further | 100 | 0.7 | 0.0 | 0.7 |
| Quiz after the lesson (5 items, 1 min each) | 0 | 0.0 | 5.0 | 5.0 |
| **Totals** | **4,500** | **30.0** | **9.0** | **39.0** |

Requested: 30 minutes. Total for the learner: 39.0 minutes, which is 1.3 times the request. The length check reads 4,500 words / 150 = 30.0 minutes.
