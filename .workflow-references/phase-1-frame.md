---
id: phase-1-frame
scope: "PHASE 1, step Frame: does the method fit, which route, how big is the bet, which guesses are fatal"
read-when: "A new topic, or a topic whose step is Frame"
depends-on: [principles, record-format]
priority: P0
tags: [workflow, phase, frame]
---

# PHASE 1 - Frame the Question

> **Scope:** From the user's first sentence to a confirmed frame. Ask **one
> question at a time, five at most** in this phase; asking for the yes in part 6
> does not count. If the user does not know, write `missing` and go on.

## 1. Look at the old topics

Read `topics/index.md`. If a lost candidate has a reopening condition that is now
true, say so and ask whether it belongs here (P-13). Otherwise say nothing.

**Then find out what already exists.** If the user brings an idea, the first question
is: "Have you already made any part of this, or something close to it?" Ask again if
you later see a sign of it, such as a folder, a draft or a tool made for it. Never
leave this as `missing` while the user can answer.

If something exists, use the route `existing`, ask who has used it, and write both
under `Notes`. The question of the topic is then "Does it help a real person?", not
"Should I build it?"

## 2. Does the method fit?

| Situation | Do this |
|-----------|---------|
| The step is cheap and can be undone in a day or two | Say: try it, do not study it (P-21). Offer to close the topic with that reason |
| Demand is already proved: people pay for it, or a customer ordered it | Say that searching for a known answer is waste. Offer to go to building |
| The doubt is technical: "can it be done at all?" | The fatal guess is about technology. The first test is a technical trial, not a talk |
| The user wants to learn or enjoy it, and claims no market | Use the route `personal`. One real user is enough |
| Anything else | Continue |

The user decides. If they want the full method anyway, continue.

## 3. Choose the route

| The user brings | Route | First question |
|-----------------|-------|----------------|
| "I want to build X" | `idea` | Who had this problem last week, and what did they do? |
| A problem or a person | `problem` | What did this person do by hand last week, and why that way? |
| Two or more options | `options` | What must be true for each one to be worth it? |
| Something that is already made, also a part or a draft | `existing` | Who has used it, and what did they do? |
| Their own need | `personal` | When did it last happen to you, and what did you do? |

For `idea`, keep the idea, but write the **problem behind it** as the candidate.
Do not suggest products in this phase.

## 4. Set the size of the bet

Ask what the user would lose if the answer is wrong. Then set the evidence bar:

| Size | The loss, roughly | Default bar |
|------|-------------------|-------------|
| `small` | up to two weeks of free time | 1 person, 0 commitments |
| `medium` | up to three months, or money that hurts a little | 5 people, 1 commitment |
| `large` | more than that, a job, savings, or other people's money | 10 people, 3 commitments |

These numbers are this package's starting defaults, not a research result. The user
may change them **now**, before the evidence comes in. For `personal`, the user is
person-1 and the bar is 1 person, 0 commitments.

If a loss would end the game (P-22), name it and ask how to keep it out of the bet.

## 5. Write the guesses

Write three to six guesses as sentences that can be false: the problem exists, it
hurts enough to act, this group can be reached, they would leave the old way,
somebody would pay, it can be built. Ask the user which are **unsure** and which are
**fatal**. A guess with two times yes is a **risky guess** (P-01). If the user
marks none, ask: "Which one would end this if it were false?"

## 6. Confirm

Show the frame in at most eight lines: right result, route, size, evidence bar, the
risky guess, what happens next. Ask for a yes or a change, and nothing else in that
message.

**Only a clear yes to the frame is a yes.** An answer to another question, a new
detail or a change is not one: save it, show the lines that changed, and ask again.

**Condition for the next step:** the user confirmed the frame, the record has a
right result, a bar and at least one risky guess, and the record check passes.
Set the step to `Evidence` and continue with `phase-2-decide.md`.
