---
id: record-format
scope: "The topic record and the index: sections, allowed values, what each step must fill, and the check by hand"
read-when: "Before creating or changing a topic record"
depends-on: [principles]
priority: P0
tags: [record, format, check]
---

# Record Format

> **Scope:** One topic is one question, kept in one file: `topics/<slug>.md`.
> `topics/index.md` has one row for each topic. `scripts/check_record.py` reads
> exactly these names, so copy them as they are. Write the content in the user's
> language.

## Rules for writing

- Write what the user tells you **at once**, in their words. If no other section fits,
  it goes under `Notes`.
- `Right result` is one paragraph and holds nothing else.
- When a `missing` is answered or a fact is corrected, change that line. Do not leave
  the old line beside the new one.
- A fact that nobody gave is `missing`. Never fill it with a guess.
- Your own thoughts go only under `Agent thinks`.
- People are `person-1`, `person-2`. No names, workplaces, addresses, phone
  numbers, email addresses or wallet addresses.
- Do not use the `|` sign inside a table cell.
- Only one kind of row is deleted: the story of a person who does not want it kept.
- Never delete a topic, a lost candidate, a test or a decision. A second test is
  `## Test 2`; a second decision is `## Decision 2`.

## Template

Add a section when its step begins, not before.

```
# Topic: <the question>

- Status: open
- Step: Frame
- Route: idea
- Size: small
- Evidence bar: 1 person, 0 commitments
- Opened: YYYY-MM-DD
- Next: <what happens next, and who does it>

## Right result

<one line: "A right result would be ...">

## Notes

- <the user's own words, what already exists, an idea kept for later>
- Needs a trial: <guesses that a talk cannot answer>

<the five questions for the person, when the step is Evidence>

## Guesses

| ID | Guess | Unsure | Fatal | State |
|----|-------|--------|-------|-------|
| G1 | <a sentence that can be false> | yes | yes | open |

## Evidence

| ID | Date | Who | Label | What happened | Guess |
|----|------|-----|-------|---------------|-------|
| E1 | YYYY-MM-DD | person-1 | told | <their own words or what was seen> | G1 |

## Candidates

| ID | Problem | Today | How often | Cost | Push | Pull | Habit | Anxiety |
|----|---------|-------|-----------|------|------|------|-------|---------|
| C1 | <problem, not product> | <what they do now> | <number> | <time, money> | <what hurts> | <what attracts> | <what is good about the old way> | <what they fear> |

## Risks

- Who uses, pays, decides, carries the risk: <four answers>
- Losses that end the game: <or none>
- Private data, money, law, health, children: <or none>

## Choice

- Chosen: C1
- By: user
- Date: YYYY-MM-DD
- Confidence: 70%
- Reason: <the user's words>

## Lost

| Candidate | Why it lost | Reopen when |
|-----------|-------------|-------------|
| C2 | <reason> | <a condition that can be seen> |

## Agent thinks

- Date: YYYY-MM-DD
- Agrees: <yes, no or partly, and why>
- Facts: E1
- Would change my mind: <one fact>

## Test 1

- Guess: G1
- Way: <the small thing that is tried>
- Pass mark: <a count or a visible event>
- Stop mark: <the result that ends the idea>
- Set on: YYYY-MM-DD
- Ends on: YYYY-MM-DD
- Result date: YYYY-MM-DD
- Result: <what happened>

## Decision 1

- Verdict: build
- Date: YYYY-MM-DD
- Reason: <result against the marks>
- Review on: YYYY-MM-DD

## Decision page

- Who: <one person or situation>
- When it happens: <the moment>
- What they do today: <the workaround>
- What gets better: <a result, not a design>
- How we will know: <a sign that can fail>
- What this will not do: <limits>

## Review 1

- Date: YYYY-MM-DD
- What happened: <against "How we will know">
- Confidence then: 70%
- Wrong guess: <ID, or none>
- Was the bet good with what we knew: <yes or no, and why>
```

## Allowed values

| Field | Values |
|-------|--------|
| Status | `open` (we work on it), `waiting` (the user talks or a test runs), `decided` (verdict `build` or `stop`; the step is `Review`), `closed` (needs `- Closed because: ...`) |
| Step | `Frame`, `Evidence`, `Compare`, `Choose`, `Test`, `Decide`, `Review` -- the step in progress |
| Route | `idea`, `problem`, `options`, `existing`, `personal` |
| Size | `small`, `medium`, `large` |
| Label | `saw` (the user watched it), `told` (a person reported a past event), `commitment` (a person gave time, money, data or an introduction **now**), `kind` (praise, a promise, an opinion about the future), `web` (a page that was opened, with its address) |
| Guess state | `open`, `supported`, `rejected` |
| Verdict | `build`, `change`, `stop`, `test again` |

Only `saw`, `told` and `commitment` count a person toward the evidence bar.
If the user goes on below the bar, add the line
`- Bar exception: <the user's reason>` under the evidence bar.

## Index

```
| Topic | Step | Status | Updated | Result |
|-------|------|--------|---------|--------|
| [<slug>](<slug>.md) | Frame | open | YYYY-MM-DD | |
```

## Check

After every step, run `python scripts/check_record.py topics/<slug>.md` (on some
systems the command is `python3` or `py`). It exits 0 when the record is complete
and in order. Fix every `FAIL` before you go on: ask the user for what is missing.
Never write an invented value to make the check pass.

**No Python, or the command is not allowed:** compare the record with the
conditions in the two phase files by hand, and tell the user
`BLOCKED (Record Check Not Run)`. Do not call it passed.

The check cannot tell whether a fact is true, a mark is sensible or the choice is
wise, and it cannot recognize a person's name.
