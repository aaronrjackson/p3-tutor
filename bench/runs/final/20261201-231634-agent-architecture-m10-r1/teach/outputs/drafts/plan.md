# Plan: lesson for O3, context and memory in an agent

Objective O3: "Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory."
Requested length: 10 minutes.
Total words: 1,500 (150 x 10). The section budgets below sum to 1,500.
Style: ASD-STE100, short sentences, one new term at a time, each defined where it first appears.
Sources check: `RESOURCES.md` does not exist yet and `lessons/` is empty. No earlier lesson to link. The lesson links to nothing earlier. The writer must create `RESOURCES.md` entries.

## The win
Given a request to the makerspace assistant, Riley decides three things: what stays in context, what is saved between sessions, and how the assistant finds one manual page.

## Time check (read this first)
Reading 10.0 min + practice 2.0 min + quiz 4.0 min = 16.0 min for the learner. That is 1.6 times the requested 10 minutes.
This is above the 1.4 limit (14.0 min). I cut the idea sections from three to two and kept the total words.
The limit still cannot be met. Reading (10.0) + the one worked task (1.0) + a four-item quiz (4.0) is already 15.0 min, with zero practice checks.
Cutting words would break the length check (visible words / 150 must stay near 10). So I keep 1,500 words and report the overrun.
Option for the launcher: ask for a 12-minute lesson, or drop to a four-item quiz and accept 1.6x.

## Parts and sections

### 1. Opening and warm-up (200 words)
- Reading 1.3 min. Practice 0.0 min (recall only, answers on demand). Total 1.3 min.
- Title, "10 minutes", the win in one sentence.
- Link to the mission: the assistant answers from long manuals and must remember each student's training status. Cost per request matters (small budget).
- Warm-up recall, from learning records:
  1. (Record 0002) Name the four beats of the agent loop: model asks for an action, the program runs it, the result goes back, repeat until a final answer or a limit.
  2. (Record 0001) What does the model know? Only its training plus the text it is given. This sets up "everything is input".
- No figure.

### 2. Section 1: The context window and what is kept between steps (300 words)
- One idea: the model has no memory of its own. At each step the program sends the whole history again, and that history must fit in the context window.
- Reading 2.0 min. Practice 0.5 min (1 multiple-choice check). Total 2.5 min.
- New terms, one at a time: token (a small chunk of text, about three quarters of a word), then context window (the most tokens the model can read in one call). Define cost as tokens sent plus tokens written.
- Concrete example (everyday): a friend on the phone who forgets everything when you pause. To get help you read the whole call from the start each time.
  - Numbers: the assistant answers "Is the laser cutter free Friday?" in 5 model calls. Each step adds about 1,000 tokens (question, tool request, calendar result, and so on). Sent tokens: 1k + 2k + 3k + 4k + 5k = 15k, not 5k.
  - Analogy parts: friend = model; reading the call from the start = resending the history; one pause = one model call; the friend's limit on how long a call they can follow = the context window. Analogy stops: a real friend would remember. The model does not.
- Nuances (3):
  - Nuance 1: the program keeps the history, not the model. It is a Python list that grows (Riley knows lists).
  - Nuance 2: cost grows faster than the step count, because each call resends all earlier steps.
  - Nuance 3: when the history is near the limit, the program must cut or summarize old steps. A long tool result (a whole manual page) fills the window fast.
- Practice check (multiple choice, 3 options of equal length): after step 4 of a request, what does the model read? Right answer: the question plus all earlier steps. Wrong answers: only the last result; only its training. Feedback for each option. Vary the position of the right answer (put it second).
- Figure 1: bar chart, one bar per model call (1 to 5), each bar a stack that grows by one block per step. Caption: "Each call carries all earlier blocks. Total tokens sent is the sum of the bars: 15k." Labels 18 units or more, viewBox about 640 wide.

### 3. Section 2: What outlives the window, saved notes and retrieval (420 words)
- One idea: anything the model must use later is written outside the window, then fetched back into the window only when needed. Two sources of fetched text: saved notes (about the student) and retrieval (about the manuals).
- Reading 2.8 min. Practice 0.5 min (1 multiple-choice check). Total 3.3 min.
- Note to the launcher: the request asked for two sections here (between sessions, and retrieval). I merged them into one "write it down, fetch it back" idea to cut the section count under the time rule. Each part keeps its own example and nuances. If the cut is not wanted, split at the figure.
- New terms, one at a time: session (one conversation that ends when the student leaves); notes or database (text or records saved by the program, outside the model); retrieval (fetching a piece of saved text into the window); just-in-time (fetch when needed, not load everything first).
- Concrete example (everyday, one analogy that maps part for part): a cook with a one-page recipe card, a 300-page cookbook shelf and a sticky note on the fridge.
  - Mapping: recipe card = context window (holds one page); cookbook shelf = the machine manuals (300 pages); book index = the search tool; page the cook opens = the retrieved page; sticky note on the fridge ("Sam: passed laser safety, May 3") = the saved note that survives to the next visit.
  - Analogy stops: a cook sees the whole index at once. The model sees only what the search tool returns.
- Worked example inside the section, using the assistant:
  - A new session starts. The window is empty. The program looks up the student in the training database and puts one line in context: "Sam: laser training passed."
  - Sam asks, "What focus setting for 3 mm acrylic?" The model calls a search tool with a short query. The tool returns the top three manual passages. Only those go into the window.
- Nuances (3):
  - Nuance 1: nothing is kept between sessions unless the program saves it. A new session starts empty.
  - Nuance 2: save facts that matter later (training status, bookings) in a database or file, in short plain lines. Do not save the whole chat.
  - Nuance 3: retrieval returns a few passages, not the manual. Just-in-time fetching keeps the window small and the cost low. A weak query fetches the wrong page, so the search tool's description matters (a later lesson).
- Practice check (multiple choice, equal-length options): the assistant must know next week that Sam passed laser training. Where does that fact live? Right answer: a database the program reads at session start (put it third). Wrong answers: the model's memory; last session's context window. Feedback for each.
- Figure 2: a diagram with the context window in the center as a small box. On the left, three stores outside it: "Training database", "Notes file", "Manual index". Arrows into the window labeled "loaded at session start" (database, notes) and "fetched when needed" (manual index, via search tool). Caption: "The window stays small. The stores are large. Arrows show what is copied in, and when."

### 4. Misconceptions where they bite (150 words)
- Reading 1.0 min. Practice 0.0 min. Total 1.0 min.
- Name three. For each: why it is tempting, then a short example that shows it is wrong (use the makerspace case).
  1. "The model remembers last week's chat." Tempting because chat apps seem to. Wrong: the app or program resends or reloads text; the model keeps nothing (NOTES.md: the chatbot that stated an outdated fact shows the model knows only training plus input).
  2. "A bigger window removes the need for retrieval." Tempting because more room looks like more memory. Wrong: every call resends and pays for all of it, and more text in the window can make the model less accurate at finding details (from the Anthropic source on context as a limited resource; the writer must check wording in the source).
  3. "Memory means the model learns from the chat." Tempting because it feels like learning. Wrong: saving a note changes the text the program loads, not the model (links to record 0001 and the out-of-scope training topic).
- Style: warning color as in the template.

### 5. Worked example, then practice with faded steps (330 words)
- Reading 2.2 min. Practice 1.0 min (one faded task). Total 3.2 min.
- Scenario for both: a student request that needs all three decisions. Worked example: "Book the 3D printer for tomorrow at 2 pm, and tell me the nozzle temperature for PETG."
  - Step 1: what goes in context now (the request, the tool list, the student's one-line training status loaded at start).
  - Step 2: the booking call. The calendar result goes into the history. Keep it short (only the free slots).
  - Step 3: the manual question. The model calls the search tool with a short query. Three passages come back. Only those enter the window.
  - Step 4: before the session ends, the program saves one line: "Booked printer, tomorrow 2 pm." Next session loads it.
  - Show the token tally for the 5 calls, one line.
- Faded task for Riley (different request): "Tell me if I am cleared for the band saw, and what blade speed the manual gives for aluminum."
  - Step 1 given: what is loaded at session start (the training line).
  - Step 2 half given: the learner names the tool call that finds the manual page.
  - Steps 3 and 4 blank: the learner says what enters the window, and what the program saves at the end (if anything). Hint: only save what matters next time.
  - Solution on demand.
- No new figure. The faded task reuses Figure 2 by reference.

### 6. Summary and Go further (100 words)
- Reading 0.7 min. Practice 0.0 min. Total 0.7 min.
- Summary, 3 to 4 lines: the model keeps nothing; the program resends the whole history each call, so tokens and cost grow; the window is limited; save what matters in a database or notes; fetch manual pages just in time with a search tool.
- A prompt: "In your own words, explain to a teammate why the assistant forgets Sam unless the program saves a note."
- Go further:
  - Primary source: Anthropic, "Effective context engineering for AI agents". The writer must find the URL by web search in this session and link it exactly as seen. Do not type it from memory.
  - Two to four other sources, found by search and recorded in `RESOURCES.md`: official docs on context windows and tokens, and one on memory or notes for agents.
  - Community: one active forum for agent builders, found by search, where Riley can test the skill.
- The page ends after "Go further". No note about quizzes or chat.

## Quiz after the lesson (not written here)
- Four items, 4.0 min. Items are fresh. They must not reuse the lesson's practice questions or give away answers: one on what is resent each call, one on where a fact survives between sessions, one on retrieval versus loading the whole manual, one on cost (a new makerspace case).

## What the plan keeps
- Rhythm in each idea section: explanation, example, labeled nuances (Nuance 1, 2, 3), multiple-choice check.
- Multiple-choice checks use equal-length options. The right answer's position varies: second in Section 1, third in Section 2. Use the first position in the quiz.
- Plain words. One new term at a time.

## Table

Reading minutes = words / 150. Practice: 0.5 per multiple-choice check, 1.0 for the faded task. Quiz: 1.0 per item, four items.

| Part | Words | Reading min | Practice min | Total min |
|---|---|---|---|---|
| 1. Opening and warm-up | 200 | 1.3 | 0.0 | 1.3 |
| 2. Section 1: context window, between steps | 300 | 2.0 | 0.5 | 2.5 |
| 3. Section 2: notes and retrieval | 420 | 2.8 | 0.5 | 3.3 |
| 4. Misconceptions | 150 | 1.0 | 0.0 | 1.0 |
| 5. Worked example and faded task | 330 | 2.2 | 1.0 | 3.2 |
| 6. Summary and Go further | 100 | 0.7 | 0.0 | 0.7 |
| Quiz after the lesson (4 items) | 0 | 0.0 | 4.0 | 4.0 |
| Totals | 1,500 | 10.0 | 6.0 | 16.0 |

Requested: 10 minutes. Total for the learner: 16.0 minutes, 1.6 times the request (see "Time check").
