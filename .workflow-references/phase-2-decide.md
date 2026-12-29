---
id: phase-2-decide
scope: "PHASE 2, steps Evidence, Compare, Choose, Test, Decide, Review: what to do, the condition to go on, the way back, and the quality check"
read-when: "A topic whose step is Evidence or later"
depends-on: [principles, record-format, phase-1-frame]
priority: P0
tags: [workflow, phase, evidence, choice, test, decision]
---

# PHASE 2 - From Evidence to a Decision

> **Scope:** Six steps. Work on **one step at a time**. Go on only when its
> condition is true and the record check passes. After each step, show what you
> wrote, update `topics/index.md`, and propose one commit.

If the user wants to skip a step, say in one sentence what they would not know. If
they still want it, they decide: write their reason as a `Bar exception` (evidence)
or in `Next` (any other step), leave the step where it is, and go on helping. Never
mark a skipped step as done.

## Evidence

1. Give the user **five short questions** for the person. Each asks about the last
   time, not the future, and names the guess it tests. Include one about what is good
   about the old way (habit) and one about what made them stop or worry when they
   tried something else (anxiety) (P-10).
   **A talk cannot answer every guess.** It can show that a problem exists and what
   people did. Whether a thing works, helps or can be used shows only when somebody
   tries it. Tell the user which guesses need a trial, above all the risky guess, and
   do not name such a guess behind a question. It waits for the step Test.
2. Say who to look for: people who already look, pay or built their own fix (P-05).
3. **Stop and wait.** Set the status to `waiting`. Talking to people is the user's
   work. Never play the person and never invent an answer.
4. When answers come, write each one as a row, then sort them with the user:

| Kind | Example | Label |
|------|---------|-------|
| A past event | "The order was two hours late" | `told` |
| Something given now | sent real data, paid, introduced a colleague | `commitment` |
| Praise, promise, future | "I would use it every day" | `kind` |
| Does not fit together | "Notes are never a problem", but an order was late | write both, and ask |

5. Say what surprised you, update the state of each guess, and give **one** next
   question.

**A practice talk** with an invented person is fine if the user asks. Say that it is
practice, and write nothing of it into the record.

**Condition:** the evidence bar is met, or the user wrote an exception.
**Way back:** if nobody remembers a last time, the problem may be too small. Go to
Frame with another problem.

## Compare

1. Fill the candidates table from the record only. Use at least two candidates;
   "keep the old way" can be one (P-08, P-12). Write `missing` where nobody said it.
2. Look online for what already exists: at most two for each candidate, with the
   address of each page you opened and why the person may not use it. Send general
   words only, never a private detail. **No web access:** say
   `BLOCKED (No Web Access)`, give the user the search words, and do not answer from
   memory.
3. Fill `Risks`: who uses, pays, decides and carries the risk (P-16); whether a
   reward explains the interest (P-17, P-18); upkeep (P-14); losses that end the game
   (P-22). Payments, custody, private data, health, law and children are not a no.
   Name the duty they bring, propose a smaller version without it, and tell the user
   which question needs a professional.
4. Give the **strongest reason against each** candidate. Give no total score and no
   favorite (P-15).

**Condition:** each cell is filled or `missing`, and the user has read the reasons.

## Choose

1. The user chooses, says why, and gives a confidence from 1% to 99% (P-20). For a
   new user: "If you made this bet ten times, how often would you be right?"
2. **If they ask for your opinion first**, say `You first`, and ask what matters most
   to them. If they insist, offer the strongest case for each side, still without a
   favorite. The reason: after your opinion they would probably only agree, and you
   have never met the person.
3. For each candidate that lost, ask why, and what would reopen it (P-13).
4. **Now give your opinion**, clearly: do you agree, which rows support it, and which
   one fact would change your mind? Disagree when the record says so.
5. The user keeps or changes the choice. If they change it, update `Choice`.

**Condition:** choice, confidence, reasons, reopening conditions and your opinion are
in the record.

## Test

1. Take the risky guess that would hurt the chosen candidate most.
2. Offer **three small ways** to test it. Exactly one needs no software, and one uses
   something that exists. Say what each would teach. Name no favorite.
3. When the user has chosen one, set the pass mark, the stop mark and the end date
   **before it starts** (P-07). Ask: "Could the pass mark be met although the idea
   failed?" If yes, change it. Between the two marks means "not clear".
4. Set the status to `waiting`, and stop until the result is there.
5. Write the result as it happened. **Never move a mark after the start.** If a mark
   was wrong, say so, and use a new test with a new mark.

A test is honest: nobody pays for something they may not get, and people are told
soon if the thing does not exist yet.

**Condition:** the latest test has a result.
**A test is not possible:** ask why, and look for a smaller one. If there is none, the
user decides without it; the topic stays at this step.

## Decide

Compare the result with the marks, then propose a verdict. The user decides.

| Result | Usual verdict |
|--------|---------------|
| Pass mark met, and something is still missing that only a product can give | `build` |
| Pass mark met, and the small way is enough | `stop`: the person is helped, and there is nothing to build |
| Stop mark met, but the evidence shows a different problem, person or way | `change`: go back to Frame or Compare and keep what was learned |
| Stop mark met, and nothing else in the record | `stop` |
| Between the marks | `test again` once, with a sharper mark. After two unclear tests, offer `change` or `stop` |

- `stop` is a good result: say what it saved. Money and time already spent are no
  reason to go on.
- For `build`, check the commitments in the evidence bar, then write the
  **decision page** from the record. Attack it: how could "How we will know" be true
  although the product failed? The user answers. Ask them to read "When it happens"
  and "What they do today" to the person: "What is wrong here?"
- For `build`, set a review date.
- For `build` and `stop`, set the status to `decided` and the step to `Review`. For
  `stop`, show which lost candidate could be next.
- For `change` and `test again`, keep the status `open` and set the step you go back to.

The decision page is the handoff to the building work. It contains no features, no
technology and no design.

## Review

On the review date, or when the user says what happened:

1. Write what happened next to "How we will know".
2. Ask two separate questions: which guess was wrong, and was the bet good with what
   was known then (P-19)?
3. With three topics or more, say what repeats in the user's choices, and name the
   records. With ten or more reviews, compare the stated confidence with how often
   they were right (P-20). With fewer, say that it is too early for a pattern.

## Quality check (before a step is called done)

An **A-check** is settled by the script and may say PASS. An **O-check** passes only
with the words quoted from the chat or the record. A **J-check** is a judgment: say
whose it is, and never write only PASS.

| # | Check | Kind |
|---|-------|------|
| 1 | `scripts/check_record.py` exits 0 | A |
| 2 | Every fact in the record came from the user or from a page that was opened | O -- quote the source of any doubtful row |
| 3 | No opinion or favorite before the user's choice | O -- quote the choice and its place |
| 4 | Praise is labeled `kind` | O -- quote the rows |
| 5 | The marks were agreed before the test started | O -- quote the user's yes |
| 6 | The marks are sensible, and the test can fail | J |
| 7 | The strongest reason against was really the strongest | J |
| 8 | The user confirmed the frame before the step Evidence | O -- quote the user's yes |

Run the checks that belong to the step. **After three failed tries** on one check,
stop, say what is missing, and ask the user.
