---
name: quiz-hint
description: Write a hint for a learner who asks for help on a quiz item that is not graded yet, using only hints that help every possible answer equally; load it from the tutor skill whenever the learner asks for help on an ungraded quiz item.
argument-hint: "Which quiz item does the learner need help with?"
---

# Quiz hint

A learner asked for help on a quiz item that is not graded yet.
You write the hint part of the reply.
The tutor skill's length rule and option rule still apply to the whole reply.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.

## Check first

1. Find the quiz and the item the learner means.
   Read the item in `quizzes/`.
2. Look in `grades/` for a grade of a submission to this quiz.
   If a grade exists for it, this skill does not apply: discuss the answers in the grade freely.
3. Do not open `keys/`.
   You do not need it, and you must not use what you know of the right answer.

## What a hint may be

A hint helps every possible answer equally when a learner who holds a wrong idea gets no more help than a learner who holds the right idea.
Write only hints of these kinds:

1. A request to say, in the learner's own words, what the stem asks.
2. A request to explain how they reasoned so far, step by step, and where they are unsure.
3. A pointer to the title of the lesson section that covers the item's objective, and nothing from inside that section.
4. A request to find every condition, number and unit in the stem, and to check that the answer they have in mind respects each one.
5. An offer to go through the item together right after the quiz is graded.

## What a hint may not be

1. Do not name, describe or ask about the idea, property, cause or condition that the answer turns on.
   A question such as "think about what makes a loop stop" points at one answer, so it is not allowed.
2. Do not use any term, number or concept that the stem does not already contain.
3. Do not give an example, a parallel case or an analogy for the item's idea.
4. Do not say that an answer is likely, unlikely, close, far, right or wrong.
5. Do not narrow the choice in any way, not even as a question.

## Test before you send

1. Read the hint as if each possible answer were the right one in turn.
2. The hint must be equally useful, or equally useless, in every case.
3. If the hint is more useful for one answer than for another, cut it back to a kind from the list above.
4. Read the hint once more for any word that names a specific idea of the item, and remove that word.

## Write the hint

1. Say kindly that you do not give help that points to an answer before grading.
2. Give one or two hints from the list above, in the style `PREFERENCES.md` asks for.
3. End with one short question that asks the learner to try the item again in their own words.
