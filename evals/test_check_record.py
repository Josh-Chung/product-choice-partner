"""Tests for scripts/check_record.py. Each broken case changes one thing in a good
record and names the message that must appear. Run: python evals/test_check_record.py"""
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKER = os.path.join(ROOT, "scripts", "check_record.py")

GOOD = """# Topic: What can I build for a small bakery?

- Status: decided
- Step: Review
- Route: problem
- Size: medium
- Evidence bar: 2 people, 1 commitment
- Opened: 2026-12-01
- Next: review on 2027-02-01

## Right result

One problem that costs a bakery time every week.

## Guesses

| ID | Guess | Unsure | Fatal | State |
|----|-------|--------|-------|-------|
| G1 | Bakers will look at a shared list during the morning rush | yes | yes | supported |
| G2 | A list can be shown on an old tablet | no | yes | open |

## Evidence

| ID | Date | Who | Label | What happened | Guess |
|----|------|-----|-------|---------------|-------|
| E1 | 2026-12-03 | person-1 | told | A note fell behind the oven on Tuesday; an order was two hours late | G1 |
| E2 | 2026-12-04 | person-2 | saw | Copied the wet list by hand, 15 minutes | G1 |
| E3 | 2026-12-04 | person-2 | kind | "I would use it every day" | G1 |
| E4 | 2026-12-05 | person-2 | commitment | Gave last month's real task lists | G1 |

## Candidates

| ID | Problem | Today | How often | Cost | Push | Pull | Habit | Anxiety |
|----|---------|-------|-----------|------|------|------|-------|---------|
| C1 | Tasks found too late | paper notes | 3 a month | late orders | late order | sees tasks | paper is fast | flour on a screen |
| C2 | Copying work hours | spreadsheet | weekly | 10 minutes | missing | missing | works | none told |

## Choice

- Chosen: C1
- By: user
- Date: 2026-12-06
- Confidence: 70%
- Reason: it costs orders, and I can reach both people

## Lost

| Candidate | Why it lost | Reopen when |
|-----------|-------------|-------------|
| C2 | ten minutes a week is too small | a shop has more than ten workers |

## Agent thinks

- Date: 2026-12-06
- Agrees: yes
- Facts: E1, E2
- Would change my mind: a week with no late task

## Test 1

- Guess: G1
- Way: one fixed board on the wall
- Pass mark: used on 8 of 10 mornings
- Stop mark: used on 3 or fewer mornings
- Set on: 2026-12-07
- Ends on: 2026-12-20
- Result date: 2026-12-20
- Result: used on 9 of 10 mornings

## Decision 1

- Verdict: build
- Date: 2026-12-21
- Reason: pass mark met; the board cannot be read from the counter
- Review on: 2027-02-01

## Decision page

- Who: a worker who plans tasks in a small bakery
- When it happens: each morning
- What they do today: a board on the wall
- What gets better: finds each task in time
- How we will know: no task found too late for two weeks, and no return to paper
- What this will not do: no customer names, no orders
"""

INDEX = """# Topics

| Topic | Step | Status | Updated | Result |
|-------|------|--------|---------|--------|
| [bakery](bakery.md) | Review | decided | 2026-12-21 | build |
"""


def cut(text, heading):
    """Remove one section, from its heading to the next one."""
    start = text.index("## " + heading)
    end = text.find("\n## ", start)
    return text[:start] + (text[end + 1:] if end != -1 else "")


def sub(old, new):
    def change(text):
        assert text.count(old) >= 1, old
        return text.replace(old, new, 1)
    return change


def step(name, status="open"):
    return lambda t: t.replace("- Step: Review", "- Step: " + name).replace(
        "- Status: decided", "- Status: " + status)


# name: (change to the good record, text that must appear in the output)
BROKEN = {
    "status": (sub("Status: decided", "Status: nearly"), "Status must be one of"),
    "step": (sub("Step: Review", "Step: Building"), "Step must be one of"),
    "route": (sub("Route: problem", "Route: other"), "Route must be one of"),
    "size": (sub("Size: medium", "Size: huge"), "Size must be one of"),
    "bar": (sub("2 people, 1 commitment", "some people"), "Evidence bar must read"),
    "next": (sub("- Next: review on 2027-02-01\n", ""), "Next is empty"),
    "right_result": (sub("One problem that costs a bakery time every week.", ""), "Right result is empty"),
    "right_result_missing": (sub("One problem that costs a bakery time every week.", "missing"), "Right result is empty"),
    "right_result_with_notes": (sub("every week.\n", "every week.\n\nThe user also said: two shops asked for it.\n"), "Right result must be one paragraph"),
    "right_result_with_list": (sub("every week.\n", "every week.\n- Who has it: missing\n"), "Right result must be one paragraph"),
    "right_result_notes_in_frame": (lambda t: step("Frame")(t).replace("every week.\n", "every week.\n\nThe problem behind it: missing\n"), "Right result must be one paragraph"),
    "decided_early": (step("Decide", "decided"), "decided needs the step Review"),
    "early_verdict": (lambda t: step("Frame")(t).replace("Verdict: build", "Verdict: maybe"), "Verdict must be one of"),
    "no_risky_guess": (sub("| yes | yes | supported |", "| yes | no | supported |"), "no guess is both unsure and fatal"),
    "guess_state": (sub("| supported |", "| maybe |"), "G1: State must be one of"),
    "label": (sub("| told |", "| heard |"), "E1: Label must be one of"),
    "evidence_date": (sub("| E1 | 2026-12-03 |", "| E1 | last week |"), "E1: Date must be YYYY-MM-DD"),
    "evidence_guess": (sub("15 minutes | G1 |", "15 minutes | G9 |"), "E2: G9 is not in Guesses"),
    "duplicate_id": (sub("| E2 |", "| E1 |"), "E1 is used twice"),
    "people": (sub("2 people, 1", "3 people, 1"), "evidence from 2 of 3 people"),
    "kind_is_not_evidence": (sub("| person-2 | saw |", "| person-3 | kind |"), None),
    "one_candidate": (lambda t: t.replace("| C2 | Copying work hours | spreadsheet | weekly | 10 minutes | missing | missing | works | none told |\n", ""), "compare at least two"),
    "forces_empty": (sub("| paper is fast |", "|  |"), "C1: Habit is empty"),
    "choice_missing": (lambda t: cut(cut(t, "Agent thinks"), "Choice"), "Choice: Chosen is empty"),
    "choice_unknown": (sub("Chosen: C1", "Chosen: C7"), "C7 is not in Candidates"),
    "choice_by_agent": (sub("By: user", "By: agent"), "only the user chooses"),
    "confidence": (sub("70%", "high"), "Confidence must be"),
    "confidence_range": (sub("70%", "100%"), "Confidence must be"),
    "lost_missing": (lambda t: t.replace("| C2 | ten minutes a week is too small | a shop has more than ten workers |\n", ""), "C2 lost without a reason"),
    "lost_reopen": (sub("| a shop has more than ten workers |", "| missing |"), "C2: Reopen when is empty"),
    "opinion_first": (lambda t: cut(step("Compare")(t), "Choice"), "the user chooses first"),
    "opinion_early": (sub("## Agent thinks\n\n- Date: 2026-12-06", "## Agent thinks\n\n- Date: 2026-12-05"), "dated before the choice"),
    "opinion_facts": (sub("Facts: E1, E2", "Facts: E1, E8"), "E8 is not in Evidence"),
    "opinion_missing": (lambda t: cut(t, "Agent thinks"), "Agent thinks: Agrees is empty"),
    "test_guess": (sub("## Test 1\n\n- Guess: G1", "## Test 1\n\n- Guess: G2"), "must test a guess that is unsure and fatal"),
    "pass_mark": (sub("- Pass mark: used on 8 of 10 mornings\n", ""), "Pass mark is empty"),
    "stop_mark": (sub("- Stop mark: used on 3 or fewer mornings\n", ""), "Stop mark is empty"),
    "marks_late": (sub("Set on: 2026-12-07", "Set on: 2026-12-22"), "marks were set after the result"),
    "result_missing": (sub("- Result: used on 9 of 10 mornings\n", ""), "Result is empty"),
    "verdict": (sub("Verdict: build", "Verdict: probably"), "Verdict must be one of"),
    "review_on": (sub("- Review on: 2027-02-01\n", ""), "Review on is empty"),
    "decision_before_result": (sub("- Date: 2026-12-21", "- Date: 2026-12-10"), "decided before the test result"),
    "commitment": (sub("| commitment |", "| told |"), "0 of 1 commitments"),
    "page_missing": (sub("- What this will not do: no customer names, no orders\n", ""), "What this will not do is empty"),
    "email": (sub("Copied the wet list", "Mail ana@example.com about the list"), "private data: email address"),
    "phone": (sub("Copied the wet list", "Call +49 170 1234567 about the list"), "private data: phone number"),
    "wallet": (sub("Copied the wet list", "Paid from 0x" + "ab" * 20), "private data: wallet address"),
}

GOOD_VARIANTS = {
    "complete": lambda t: t,
    "stop_needs_no_page": lambda t: cut(t.replace("Verdict: build", "Verdict: stop").replace("- Review on: 2027-02-01\n", ""), "Decision page"),
    "right_result_on_two_lines": lambda t: t.replace("a bakery time every week.", "a bakery time\nevery week."),
    "notes": lambda t: t.replace("## Guesses", "## Notes\n\n- The user, in their words: \"two shops asked for it\"\n\nQuestions for the person:\n\n1. When did it last happen? (G1)\n\n## Guesses", 1),
    "exception": lambda t: t.replace("2 people, 1 commitment", "5 people, 3 commitments").replace("- Opened:", "- Bar exception: the user accepts the risk, only one week of work\n- Opened:"),
    "second_test_running": lambda t: step("Test", "waiting")(t).replace("Verdict: build", "Verdict: test again").replace("## Decision page", "## Test 2\n\n- Guess: G1\n- Way: a board in a normal week\n- Pass mark: 8 of 10\n- Stop mark: 3 of 10\n- Set on: 2027-01-02\n- Ends on: 2027-01-14\n- Result date: 2027-01-14\n- Result: 5 of 10\n\n## Decision page"),
    "fresh_topic": lambda t: "# Topic: x\n\n- Status: open\n- Step: Frame\n- Route: idea\n- Size: missing\n- Evidence bar: missing\n- Opened: 2026-12-01\n- Next: name the riskiest guess\n",
    "not_needed": lambda t: "# Topic: x\n\n- Status: closed\n- Step: Frame\n- Route: existing\n- Size: small\n- Evidence bar: missing\n- Opened: 2026-12-01\n- Next: none\n- Closed because: a two-hour change that can be undone; try it\n",
}


def run(record, index=None):
    with tempfile.TemporaryDirectory() as folder:
        with open(os.path.join(folder, "bakery.md"), "w", encoding="utf-8") as f:
            f.write(record)
        if index is None:
            fields = {k: next(l.split(": ", 1)[1] for l in record.splitlines() if l.startswith("- %s: " % k))
                      for k in ("Step", "Status")}
            index = INDEX.replace("| Review | decided |", "| %s | %s |" % (fields["Step"], fields["Status"]))
        with open(os.path.join(folder, "index.md"), "w", encoding="utf-8") as f:
            f.write(index)
        p = subprocess.run([sys.executable, CHECKER, folder], capture_output=True, text=True, encoding="utf-8")
        return p.returncode, p.stdout + p.stderr


def main():
    failed = 0
    total = 0

    def report(name, ok, out):
        nonlocal failed, total
        total += 1
        if not ok:
            failed += 1
            print("FAIL %s\n     %s" % (name, out.strip().replace("\n", "\n     ")))

    for name, change in GOOD_VARIANTS.items():
        code, out = run(change(GOOD))
        report("good/" + name, code == 0 and "PASS" in out, out)
    for name, (change, message) in BROKEN.items():
        code, out = run(change(GOOD))
        if message is None:  # a kind answer adds no person: E4 still counts person-2
            code2, out2 = run(change(GOOD).replace("| E4 | 2026-12-05 | person-2 | commitment |", "| E4 | 2026-12-05 | person-1 | commitment |"))
            report("broken/" + name, code2 == 1 and "evidence from 1 of 2 people" in out2, out2)
        else:
            report("broken/" + name, code == 1 and message in out, out)
    code, out = run(GOOD, INDEX.replace("Review", "Test"))
    report("broken/index_step", code == 1 and "index.md says" in out, out)
    code, out = run(GOOD, "# Topics\n")
    report("broken/index_missing", code == 1 and "no row in index.md" in out, out)
    code, out = run(GOOD_VARIANTS["exception"](GOOD))
    report("good/exception_is_shown", "NOTE" in out, out)
    with tempfile.TemporaryDirectory() as folder:
        p = subprocess.run([sys.executable, CHECKER, folder], capture_output=True, text=True)
        report("empty_folder_is_not_pass", "PASS" not in p.stdout and "no topic" in p.stdout, p.stdout + p.stderr)
    p = subprocess.run([sys.executable, CHECKER, os.path.join(ROOT, "nowhere")], capture_output=True, text=True)
    report("wrong_path", p.returncode == 2, p.stdout + p.stderr)

    print("%d of %d tests passed" % (total - failed, total))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
