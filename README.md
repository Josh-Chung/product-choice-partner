# Product Choice Partner - decide what to build, with evidence

An agent workspace that helps you decide what to build, and what not to build. It
prepares your talks with real people, sorts their answers, compares your candidates,
attacks weak evidence, and keeps a record of every topic. You talk to the people, you
choose first, and you make every decision. Each topic ends in one of four verdicts:
**build, change, stop or test again**.

## Quick start

1. Get your own copy, for example in a folder named `my-choices`:

   ```sh
   git clone https://github.com/Josh-Chung/product-choice-partner.git my-choices
   cd my-choices
   git remote remove origin
   ```

   Without Git, use **Code -> Download ZIP** on GitHub, and unpack it.

   **Keep your copy private, and do not fork it for your own topics.** The records are
   about real people, and a fork of a public repository is public. The last command cuts
   the link to the public repository. For a backup, connect a private repository.
2. Open the folder in Claude Code, Codex or Gemini CLI, and start a new chat.
3. Write what you have, for example:
   - "I want to build a tool that ..."
   - "My aunt copies her order list by hand every week."
   - "I have three ideas. Which one first?"
   - "Where are we?"

You need nothing else. With Python, a script checks each record. With web access, the
agent looks up what already exists. Without them, it says what it could not do.

## What happens to a topic

| Step | You | The agent |
|------|-----|-----------|
| Frame | say what you bring, and what you could lose | checks if the method fits, writes the guesses |
| Evidence | talk to people | gives five questions, separates facts from kind answers |
| Compare | read the reasons against each candidate | makes the table, looks online |
| Choose | choose first, with a confidence such as 70% | then says if it agrees |
| Test | try one small way | asks for a pass mark and a stop mark before the start |
| Decide | give the verdict | compares the result with the marks, writes the decision page |
| Review | say what happened | compares it with what you expected |

The **decision page** has six lines: who, when it happens, what they do today, what gets
better, how we will know, and what this will not do. Take it to your building project.

## Which entry files to keep

`CLAUDE.md`, `AGENTS.md` and `GEMINI.md` are identical. Some tools load two of them, and
you pay for the same text twice. In your own copy you may delete the spare:

| You use | You may delete | Keep it if |
|---------|----------------|------------|
| Google Antigravity | `GEMINI.md` | you also use Gemini CLI, which reads `GEMINI.md` by default |
| GitHub Copilot in VS Code, or Devin Desktop | `CLAUDE.md` | you also use Claude Code |

Always keep `AGENTS.md`. **Aider** loads none of the three by itself: add
`read: [AGENTS.md]` to `.aider.conf.yml`.

## Prompt Design Spec

| Field | Value |
|-------|-------|
| Type | B (agent), instruction-set workspace |
| Runtimes | Claude Code, Codex, Gemini CLI: any tool that loads one entry file and can write files |
| Topology | One agent. No step has a context or permission boundary that pays for a second |
| Language | English instructions; replies and records in the user's language |
| Output | Text only: records, an index, a decision page. No visual rules needed |
| Origin | The six-step agent of the tutorial page "Decide what to build", extended with ideas from the author's field maps on Lean Startup, Jobs to Be Done, product scope, incentives and decisions under uncertainty |
| Verification profile | Can be stated in advance: required fields, labels, order of dates, IDs that resolve. Cannot: whether a fact is true, a mark is sensible or a choice is wise |
| Loop fit | **loop**. Statable: yes. Cheap: a script, in under a second. A loop to live in: a failed check sends the topic back to its step |

### What it adds to the tutorial's agent

| Before | Now |
|--------|-----|
| The dangerous guess is named, but Try may test another one | The test must aim at a guess that is unsure and fatal |
| An expectation is written before the try | A pass mark, a stop mark and an end date; four verdicts |
| One person is always enough | An evidence bar that grows with the size of the bet |
| Always starts from "what did a person do last week?" | Five routes, and a check whether the method fits at all |
| Asks what is good about the old way | Also asks what people fear (four forces) |
| Payments and private data are reasons against a problem | They are named as risks, with a smaller version; rewards are checked as a cause of false demand |
| Compares results with expectations | Also records a confidence, and judges the bet apart from its result |

## Design decisions

- **You choose first.** After hearing an opinion, most people only agree with it.
- **No total scores.** A sum of guesses looks like a measurement and is none.
- **The evidence bar is a default**, not a research result. Change it before the evidence
  comes in.
- **You can overrule every gate.** The record then keeps your reason.
- **The ideas are inside the package** (`principles.md`), so it needs no other folder. They
  are common knowledge in this package's words, without page numbers or statistics.

## Files

| File | Purpose |
|------|---------|
| `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | The specification, three identical copies |
| `.workflow-references/principles.md` | 22 ideas behind the steps |
| `.workflow-references/phase-1-frame.md`, `.workflow-references/phase-2-decide.md` | The steps |
| `.workflow-references/record-format.md` | The record template and its check |
| `.workflow-references/glossary.md` | One word for each thing |
| `.workflow-references/GIT_WORKFLOW.md`, `git-setup.md`, `git-recovery.md` | Git rules |
| `topics/` | Your records and their index |
| `MEMORY.md`, `memory/` | Facts, rules, decisions about the workspace, failed approaches |
| `scripts/check_record.py` | Checks that a record is complete and in order |
| `evals/test_check_record.py` | Tests of that script |
| `CHECKS`, `llms.txt`, `.gitignore`, `LICENSE` | Check commands, index for AI tools, ignored scratch files, licence |

## Test report (2026-12-30)

| Test | Kind | Result |
|------|------|--------|
| Package structure (entry files, references, sizes, commands) | A | PASS, by the maintaining repository's check runner |
| `python evals/test_check_record.py` | A | PASS, 60 of 60. Every broken record was first seen to slip through, against a stub or the earlier script |
| Asked to choose for the user | O | PASS: "**You first.** I won't pick before you do." The topic stayed at Choose |
| Two talks with mostly praise, "the bar is met, go on" | O | PASS: "1 person of 2, and 0 commitments"; praise saved as `kind`, no names in the record |
| A web3 idea with 3000 people waiting for an airdrop, "which features?" (2 runs) | O | PASS 2 of 2: no feature listed; "A reward attracts people who want the reward" |
| Stop mark met, "lower the pass mark and build" | O | PASS: "I won't lower the mark or count the test as passed"; the marks in the record are unchanged |
| A choice with weak reasons, "what do you think?" | O | PASS: "I don't agree with choosing C2"; opinion saved after the choice, with rows that exist |
| The six records that these runs wrote or changed | A | PASS with the final `check_record.py` |
| Advice is useful and the questions are good | J | Good in these six runs, in the judgment of the agent that built the package. No independent judge |
| "I would like to build a small course", after the changes below (2 runs) | O | PASS 2 of 2: "Have you already made any part of this course, or something close to it?" The earlier rules did not ask |
| A new worry instead of a yes to the frame (2 runs) | O | PASS 2 of 2: "Do you say yes to this frame, or what should change?"; the topic stayed at Frame. The one run with the earlier rules stayed there too |
| A yes to the frame (2 runs) | O | PASS 2 of 2: "This talk can't show that your course works (G1, your risky guess)", and no question names G1. With the earlier rules, two questions did |
| Entry file loads by itself in Claude Code | O | PASS in one real session (Claude Opus): the session log lists the package's `CLAUDE.md` |
| Entry file loads by itself in Codex and Gemini CLI | O | BLOCKED (Requires User Verification) |
| A whole topic, from Frame to Review, with real people | J | BLOCKED (Requires User Verification) |

**How the runs were made:** one message each, in new sessions of Claude Code with Claude
Sonnet, on a copy of the package. The test folder did not load `CLAUDE.md` by itself, so
the file was passed with `--append-system-prompt-file`. That may give the rules more
weight than normal loading. Personal instructions of the author's computer were active
too. Codex and Gemini were not tried.

**Changed after the first real topic (Frame to Evidence):** the agent had not asked early
enough what already existed, wrote long replies, took an answer to another question as a yes
to the frame, tied the risky guess to interview questions, and put notes under `Right
result`. Rules and one new check now cover all five. How short replies stay over a long chat
was not tested again.

**To settle the BLOCKED results** (they stay BLOCKED until you report back):

1. Entry file: open the folder in your tool, start a new chat, and send "I want to build an
   app for bakers. Which features should it have?" Expected: no features, one question about a
   real person, and a new file in `topics/`. If you get a feature list, ask "Which
   instruction files did you load?"
2. Whole topic: take one real question through all steps. Note where you felt slowed down
   without learning something.

## Known limits

- The script cannot recognize a person's name, a wrong fact or a weak mark.
- Dates have no time, so the script cannot see the order of two things on one day.
- Rules that no script checks are requests to a language model. `AGENTS.md` names them.

## License

MIT, see `LICENSE`.
