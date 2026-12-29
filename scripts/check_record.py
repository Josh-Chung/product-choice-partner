#!/usr/bin/env python3
"""Check topic records for missing parts and wrong order. Standard library only.

Usage:  python scripts/check_record.py [topics-folder | one-record.md]
Exit:   0 = every record passes; 1 = a record fails; 2 = wrong path

It proves that a record is complete and in order. It cannot tell whether a fact is
true, a mark is sensible, or the choice is wise. It cannot see a person's name.
The record format is in .workflow-references/record-format.md.
"""
import os
import re
import sys

STEPS = ["Frame", "Evidence", "Compare", "Choose", "Test", "Decide", "Review"]
STATUS = ["open", "waiting", "decided", "closed"]
ROUTES = ["idea", "problem", "options", "existing", "personal"]
SIZES = ["small", "medium", "large"]
LABELS = ["saw", "told", "commitment", "kind", "web"]
COUNTED = ["saw", "told", "commitment"]  # labels that count a person as evidence
STATES = ["open", "supported", "rejected"]
VERDICTS = ["build", "change", "stop", "test again"]
PAGE = ["Who", "When it happens", "What they do today", "What gets better",
        "How we will know", "What this will not do"]
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PRIVATE = [
    ("email address", re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")),
    ("phone number", re.compile(r"\+\d[\d ()-]{7,}\d")),
    ("wallet address", re.compile(r"\b0x[0-9a-fA-F]{40}\b|\bbc1[0-9a-z]{25,}\b")),
]


def empty(value):
    return (value or "").strip().lower() in ("", "missing", "-", "...")


def fields(lines):
    found = {}
    for line in lines:
        m = re.match(r"^- ([^:]+):\s*(.*)$", line)
        if m:
            found[m.group(1).strip()] = m.group(2).strip()
    return found


def table(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines if l.strip().startswith("|")]
    if len(rows) < 2:
        return []
    head = rows[0]
    return [dict(zip(head, r + [""] * (len(head) - len(r)))) for r in rows[2:] if any(r)]


def split(text):
    parts, name = {"": []}, ""
    for line in text.splitlines():
        if line.startswith("## "):
            name = line[3:].strip()
            parts[name] = []
        else:
            parts[name].append(line)
    return parts


def latest(parts, kind):
    """The section 'Test 3' or 'Decision 2' with the highest number."""
    numbers = [int(m.group(1)) for m in (re.match(r"^%s (\d+)$" % kind, p) for p in parts) if m]
    if not numbers:
        return kind + " 1", {}
    name = "%s %d" % (kind, max(numbers))
    return name, fields(parts[name])


def check(text):
    bad, notes = [], []
    parts = split(text)
    head = fields(parts[""])

    def need(where, data, names):
        for n in names:
            if empty(data.get(n)):
                bad.append("%s: %s is empty" % (where, n))

    def one_of(where, name, value, allowed):
        if value not in allowed:
            bad.append("%s%s must be one of: %s" % (where, name, ", ".join(allowed)))

    def is_date(where, name, value):
        if not DATE.match(value or ""):
            bad.append("%s: %s must be YYYY-MM-DD" % (where, name))
            return None
        return value

    for kind, pattern in PRIVATE:
        if pattern.search(text):
            bad.append("private data: %s" % kind)

    one_of("", "Status", head.get("Status"), STATUS)
    one_of("", "Step", head.get("Step"), STEPS)
    one_of("", "Route", head.get("Route"), ROUTES)
    if not head.get("Next"):
        bad.append("Next is empty")
    if head.get("Status") == "closed":
        if empty(head.get("Closed because")):
            bad.append("Closed because is empty")
        return bad, notes
    at = STEPS.index(head["Step"]) if head.get("Step") in STEPS else 0

    right = "\n".join(parts.get("Right result", [])).strip()
    if re.search(r"\n\s*(\n|[-*] |\d+\. )", right):
        bad.append("Right result must be one paragraph; everything else goes under Notes")

    guesses = table(parts.get("Guesses", []))
    evidence = table(parts.get("Evidence", []))
    candidates = table(parts.get("Candidates", []))
    lost = {r.get("Candidate"): r for r in table(parts.get("Lost", []))}
    ids = {}
    for name, rows in (("Guesses", guesses), ("Evidence", evidence), ("Candidates", candidates)):
        seen = [r.get("ID") for r in rows]
        for i in sorted(set(x for x in seen if seen.count(x) > 1)):
            bad.append("%s is used twice in %s" % (i, name))
        ids[name] = set(seen)

    def resolve(where, value, name):
        for i in re.findall(r"\b[A-Z]\d+\b", value or ""):
            if i not in ids[name]:
                bad.append("%s: %s is not in %s" % (where, i, name))

    for g in guesses:
        one_of(g.get("ID", "?") + ": ", "State", g.get("State"), STATES)
    risky = set(g.get("ID") for g in guesses if g.get("Unsure") == "yes" and g.get("Fatal") == "yes")
    for e in evidence:
        i = e.get("ID", "?")
        one_of(i + ": ", "Label", e.get("Label"), LABELS)
        is_date(i, "Date", e.get("Date"))
        resolve(i, e.get("Guess"), "Guesses")

    bar = re.match(r"^(\d+) (?:people|person), (\d+) commitments?$", head.get("Evidence bar", ""))
    excused = not empty(head.get("Bar exception"))
    if excused:
        notes.append("evidence bar not required, by the user: " + head["Bar exception"])

    def below(have, want, message):
        if have < want:
            (notes if excused else bad).append(message % (have, want))

    if at > 0:  # Frame is done
        one_of("", "Size", head.get("Size"), SIZES)
        if not bar:
            bad.append("Evidence bar must read like: 5 people, 1 commitment")
        if empty(" ".join(parts.get("Right result", []))):
            bad.append("Right result is empty")
        if not risky:
            bad.append("no guess is both unsure and fatal")
    if at > 1 and bar:  # Evidence is done
        people = set(e.get("Who") for e in evidence if e.get("Label") in COUNTED)
        below(len(people), int(bar.group(1)), "evidence from %d of %d people")
    if at > 2:  # Compare is done
        if len(candidates) < 2:
            bad.append("compare at least two candidates; keeping the old way can be one")
        for c in candidates:
            for k in ("Problem", "Today", "How often", "Cost", "Push", "Pull", "Habit", "Anxiety"):
                if not c.get(k):
                    bad.append("%s: %s is empty (write 'missing' if nobody said it)" % (c.get("ID", "?"), k))

    choice = fields(parts.get("Choice", []))
    thinks = fields(parts.get("Agent thinks", []))
    if thinks and empty(choice.get("Chosen")):
        bad.append("Agent thinks came before Choice: the user chooses first")
    if at > 3:  # Choose is done
        need("Choice", choice, ["Chosen", "Date", "Reason"])
        need("Agent thinks", thinks, ["Date", "Agrees", "Facts", "Would change my mind"])
    if not empty(choice.get("Chosen")):
        resolve("Choice", choice["Chosen"], "Candidates")
        if choice.get("By") != "user":
            bad.append("Choice: By must be user; only the user chooses")
        c = re.match(r"^(\d{1,2})%$", choice.get("Confidence", ""))
        if not c or int(c.group(1)) == 0:
            bad.append("Choice: Confidence must be 1% to 99%")
        for i in sorted(ids["Candidates"] - set(re.findall(r"\bC\d+\b", choice["Chosen"]))):
            if i not in lost or empty(lost[i].get("Why it lost")):
                bad.append("%s lost without a reason" % i)
            elif empty(lost[i].get("Reopen when")):
                bad.append("%s: Reopen when is empty" % i)
        if thinks:
            resolve("Agent thinks", thinks.get("Facts"), "Evidence")
            a, b = is_date("Agent thinks", "Date", thinks.get("Date")), is_date("Choice", "Date", choice.get("Date"))
            if a and b and a < b:
                bad.append("Agent thinks is dated before the choice")

    name, test = latest(parts, "Test")
    result_date = None
    if test or at > 4:
        need(name, test, ["Guess", "Way"])
        if test and not set(re.findall(r"\bG\d+\b", test.get("Guess", ""))) & risky:
            bad.append("%s must test a guess that is unsure and fatal" % name)
    if at > 4 or not empty(test.get("Result")):  # Test is done
        need(name, test, ["Pass mark", "Stop mark", "Result"])
        start = is_date(name, "Set on", test.get("Set on"))
        result_date = is_date(name, "Result date", test.get("Result date"))
        if start and result_date and start > result_date:
            bad.append("%s: marks were set after the result" % name)

    name, decision = latest(parts, "Decision")
    if head.get("Status") == "decided" and at < 6:
        bad.append("Status decided needs the step Review")
    if decision or at > 5:
        one_of(name + ": ", "Verdict", decision.get("Verdict"), VERDICTS)
        need(name, decision, ["Reason"])
        day = is_date(name, "Date", decision.get("Date"))
        if at > 5 and day and result_date and day < result_date:
            bad.append("%s: decided before the test result" % name)
        if decision.get("Verdict") == "build":
            need(name, decision, ["Review on"])
            need("Decision page", fields(parts.get("Decision page", [])), PAGE)
            if bar:
                gave = sum(e.get("Label") == "commitment" for e in evidence)
                below(gave, int(bar.group(2)), "%d of %d commitments")
    return bad, notes


def check_index(path, record_name, text):
    head = fields(split(text)[""])
    if not os.path.exists(path):
        return ["no index.md beside the record"]
    with open(path, encoding="utf-8") as f:
        rows = [r for r in table(f.read().splitlines()) if "(%s)" % record_name in r.get("Topic", "")]
    if not rows:
        return ["no row in index.md"]
    return ["index.md says %s %s, the record says %s" % (k, rows[0].get(k), head.get(k))
            for k in ("Step", "Status") if rows[0].get(k) != head.get(k)]


def main(args):
    target = args[0] if args else "topics"
    if os.path.isdir(target):
        files = sorted(os.path.join(target, n) for n in os.listdir(target) if n.endswith(".md") and n != "index.md")
    elif os.path.isfile(target):
        files = [target]
    else:
        print("not found: " + target)
        return 2
    if not files:
        print("no topic records to check in " + target)
        return 0
    failed = 0
    for path in files:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        bad, notes = check(text)
        bad += check_index(os.path.join(os.path.dirname(path) or ".", "index.md"), os.path.basename(path), text)
        for n in notes:
            print("NOTE %s: %s" % (os.path.basename(path), n))
        for b in bad:
            print("FAIL %s: %s" % (os.path.basename(path), b))
        failed += bool(bad)
    if failed:
        print("%d of %d records failed" % (failed, len(files)))
        return 1
    print("PASS %d records: complete and in order (this does not judge the choice)" % len(files))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
