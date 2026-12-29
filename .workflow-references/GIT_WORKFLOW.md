---
id: git-workflow
scope: "Git conventions: commit format, branch naming, merge strategy, PR rules, updating from the remote. Repo init, per-device setup and undo live in git-setup.md and git-recovery.md"
read-when: "Session start in a repo with a remote, and any git operation (commit, branch, merge, push, PR, undo, repo init), or a leaked secret"
depends-on: []
priority: P0
tags: [git, workflow, commits, branches, pr]
---

# Git Workflow (Solo + Team)

**Dual-track:** Solo (speed + safety) and Team (+ branch protection, review). Both follow the Shared Core. If no clear statement, default to Team mode.

**Entry points:**

- Saving changes -> this file, in full. Commit often: **one commit = one meaningful
  action** -- code creation, modification, deletion, bug fix, doc update, or config
  change.
- First git operation of a session, cutting a branch from `main`, merging into
  `main`, or pushing -> A.9.
- Asking the user to merge -> A.11.
- Repository init, a missing `.gitignore`, `.gitattributes`, `CHANGELOG.md` or PR
  template, a failed per-device check, or protecting `main` -> `git-setup.md`.
- Undoing a change, recovering lost work, or a leaked secret -> `git-recovery.md`.

---

## Part A - Shared Core (Both Modes)

**Git boundary (governs every rule here, both modes):** push, merge, and branch
deletion need the user's approval. The agent names the exact command; the user
runs or approves it. Where a rule says "push", "merge", or "delete the branch",
read "propose it, then act on approval". Local work (branch, stage, commit) needs
no approval and should stay frequent.

**Exception -- updating from the remote (A.9):** `git fetch`, and a fast-forward
of a clean branch to commits the remote already has, need no approval: they lose
nothing. Report what came in. A rebase or a real merge does need it.

**Exception -- a merged local branch (A.1):** deleting it needs no approval, because its
commits are already in the branch it went into.

### A.0 Default Branch Name Convention

`main` in this file means the repository's real default branch. Detect it once
per session; never assume the name, and never create a branch called `main`
because these rules mention it.

1. `git symbolic-ref --short refs/remotes/origin/HEAD`, without `origin/`.
2. If that fails and `gh auth status` succeeds:
   `gh repo view --json defaultBranchRef -q .defaultBranchRef.name`.
3. If both fail: the only one of `main` / `master` / `trunk` that exists locally.
4. Still ambiguous: ask the user once and remember it for the session.

### A.1 Branch Deletion Protection

**Never delete:** `main`, or the branch you are on.

**A merged local branch:** after a merge the user approved, delete it without asking if
`<target>`, the branch it went into, is pushed (or has no remote) and
`git merge-base --is-ancestor <branch> <target>` exits 0. Use `git branch -d`, never `-D`.
Run the check first: `-d` alone also deletes a pushed branch that was never merged.
Report the tip SHA. Ask before deleting any other branch, such as one on the remote.

**A branch with unmerged commits:** never delete it on your own initiative --
only when the user explicitly asks for that branch by name. Before deleting,
report what is on it and whether that work already exists elsewhere;
afterwards, give the tip SHA, because `git branch -D` is recoverable from the
reflog only while someone still knows it.

**A squash-merged branch looks unmerged:** `main` holds one new commit instead of
the branch's own, so `git branch -d` refuses. Run
`gh pr view <n> --json state,headRefOid`. State `MERGED` and `headRefOid` equal to
the local tip: propose `git branch -D <branch>` and give the tip SHA. Otherwise
treat it as unmerged. Later work starts on a new branch.

### A.2 Repository Initialization

New repository, or a `.gitignore`, `.gitattributes`, `CHANGELOG.md` or PR template
is missing -> read `git-setup.md` A.2, before the first commit.

### A.3 Commit Message Format

Conventional Commits, for every commit. The `CHANGELOG.md` rule uses the same
format, so history and changelog stay aligned.

```
<type>(<scope>): <short description in imperative mood, <=72 chars>

[optional body: explain what and why, not how]

[optional footer: related issue, breaking change]
```

**Allowed types:**

| Type | Use for |
|------|---------|
| `feat` | New feature |
| `fix` | Bug fix |
| `refactor` | Refactor that is not a feat or a fix |
| `docs` | Documentation only |
| `test` | Add or change tests |
| `chore` | Build, deps, tooling, housekeeping |

**Good:**

```
feat(auth): add JWT token refresh mechanism

fix(login): handle empty password error

Closes #42
```

**Bad:** `fix bug`, `update`, `aaa`.

**Golden rules:**
- Imperative mood: "add", not "added" or "adds".
- Describe **what** and **why**, not how. The diff already shows how.
- Subject line <=72 characters. Wrap the body at ~100.

### A.4 Branch Naming Convention

Kebab-case, short, no personal identifiers (no `josh/...`).

| Purpose | Format | Example |
|---------|--------|---------|
| New feature | `feature/<short-description>` | `feature/user-login` |
| Bug fix | `fix/<short-description>` | `fix/login-redirect` |
| Documentation | `docs/<short-description>` | `docs/api-guide` |
| Refactor | `refactor/<short-description>` | `refactor/auth-module` |
| Urgent prod fix | `hotfix/<short-description>` | `hotfix/payment-crash` |

### A.5 Branches Have Short Lives

One branch, one logical change.

| Condition | Action |
|-----------|--------|
| Branch merged into `main` | Delete the local branch without asking, after the check in A.1 |
| Branch older than a week | Ask the user: ship it, or, if unpushed, bring it up to date (A.9) |
| Branch name does not fit the work | Not pushed: propose `git branch -m <new-name>`. Pushed: keep the name |
| Branch ready to merge into `main` | Every accumulated check passes, or each failure is recorded FAILED or BLOCKED with its reason. Run the A-checks with `sh scripts/check-artifact.sh <package>` if the repository has that script; otherwise run the project's own tests |

### A.6 Push to a Remote (Backup)

**The agent proposes the push; the user runs or approves it** (Git boundary).

| Condition | Action |
|-----------|--------|
| Before proposing any push | Update from the remote first (A.9): a branch that is behind or diverged is brought up to date before the push is proposed |
| Every accumulated check passed OR user says work is done | Propose the push |
| Local repo has no remote configured | Prompt user to connect a remote |

### A.7 Core Pull Request Rules

| Condition | Action |
|-----------|--------|
| Before creating a PR | Ask user if any issue links to this PR; if yes, add `Closes #<n>` |
| PR diff exceeds ~400 lines | Split into smaller PRs where possible |
| PR description | Say why, what was rejected, and what is uncertain; the diff already shows what. Copy lasting reasons into a commit message or a file: PR comments stay on the platform |
| PR title | Use Conventional Commits format (same as A.3) |
| Merge method | **Merge commit** (`gh pr merge <n> --merge`), as `--no-ff` does locally: every commit stays, and the merge can be undone as one unit. One method per project: where the project or an outside repository uses squash or rebase, follow it |
| Branch holds "wip" commits | Before the first push, propose combining them: `git reset --soft $(git merge-base main HEAD)`, then commit again in clear steps. Once pushed, leave them: tidying would need a forced push |

### A.8 Temp File Clearing (Commit Gate + Task End)

| Condition | Action |
|-----------|--------|
| Staging for a commit | Stage by path, not `git add .` or `git add -A`. Then read `git diff --cached` in full and unstage whatever this change does not need: a secret, generated output, an unrelated edit |
| A large file is staged (about 5 MB or more), or a binary that will change often | Ask before committing: every version stays in every clone, even after deletion. Offer Git LFS (must match the code version), a release (finished product), or storage outside the repository. GitHub warns above 50 MiB and blocks above 100 MiB |
| Before every commit | Delete the temp files this run created (default location `.tmp/`), then read `git status --porcelain`: a staged temp path is unstaged (`git restore --staged <path>`) and deleted before the commit |
| Task finished (with or without a commit) | Run the same clear pass; report what was removed, or state that none were created |
| A stray file this run did not create | Never delete it -- list it and ask the user |
| Deliverables, source, docs, `MEMORY.md` | Never temp; the clear pass never touches them |

### A.9 Update From the Remote Before Building on a Branch

Another device or session can push at any time. Work built on an old copy fails
late, as a rejected push or a merge conflict.

**When:** the first git operation of a session; before cutting a branch from
`main`; before merging into `main`; before proposing a push. `<branch>` below is
the branch about to be built on, merged into, or pushed. No remote: skip this
section.

**Compare (read-only):**

```
git fetch --prune origin
git rev-list --left-right --count <branch>...origin/<branch>
```

The output is `<ahead> <behind>`: commits only here, then commits only on the
remote. "Clean" below means `git status --porcelain --untracked-files=no`
prints nothing.

| State | Action |
|-------|--------|
| `0 0` -- up to date | Proceed |
| `N 0` -- ahead only | Proceed; the N commits are unpushed (A.6) |
| `0 N` -- behind, clean | Fast-forward, no approval needed (Git boundary): `git merge --ff-only --no-overwrite-ignore origin/<branch>` on `<branch>`, or `git fetch origin main:main` to move `main` while another branch is checked out (it refuses anything but a fast-forward). Report the incoming commits, then proceed |
| `0 N` -- behind, uncommitted changes | Stop. Report the incoming commits (`git log --oneline <branch>..origin/<branch>`) and the changed files; propose committing first, then the fast-forward. Never stash or discard changes on your own initiative |
| `N M` -- diverged | Stop and report both sides (`git log --oneline origin/<branch>..<branch>` and `git log --oneline <branch>..origin/<branch>`). Count the local commits no remote has: `git rev-list --count <branch> --not --remotes`. Equal to N: propose `git rebase --rebase-merges origin/<branch>`, which replays them on the newest remote commit. Fewer than N: some are already pushed to another branch, and a rebase would copy them -- propose `git merge origin/<branch>` instead. Act on approval |
| A local branch cut from an older `main` | After `main` is current: unpushed, propose `git rebase --rebase-merges main` (without the option, merges inside the branch are lost); already pushed, leave it -- the merge into `main` (B.1) brings it up to date |
| A rebase or merge stops on a conflict | Stop and list the conflicting files; never resolve one without showing it. Name each side by its branch and show its content; never choose by the words "ours" and "theirs". They change places: in a merge "ours" is the current branch, in a rebase "theirs" is the user's own work. `git rebase --abort` or `git merge --abort` returns to the state before |
| A rebase has finished | Its commits are new combinations nobody has tested: run the checks again before proposing a merge or push |
| `git fetch` fails (offline, no access) | Say so: the remote state is unknown. Local work may continue; compare again before any merge or push |
| A push is rejected (`fetch first` or `non-fast-forward`) | The remote moved since the last comparison: run this section again. Never force-push |
| A hook or a server rule refuses a commit or push | Stop. The refusal is a question, not an obstacle: show its message and any commits that would be lost, then ask. Never add `--no-verify` or switch a protection off on your own initiative, even when the message suggests it |

**Never:** a plain `git pull` (on a diverged branch it can create an unplanned
merge commit -- use the comparison and the table above), or `git push --force`
to `main`.

**Workflow files changed on the remote (after every `git fetch`):** the user hears
about it before the update. Run for `<branch>`, and for `main` if it is another branch:

```
git diff --name-status <branch>...origin/<branch> -- CLAUDE.md AGENTS.md GEMINI.md MEMORY.md GIT_WORKFLOW.md memory .memory .workflow-references .claude .codex .gemini .agents .githooks
```

Add the folder of this repository's own Git hooks if it is another one, and any file its
hooks run, such as a script in another folder.

If it prints nothing, say nothing. Otherwise read the diff and tell the user, for each file:

- **Where:** the path, the section, and the commit
  (`git log --oneline <branch>..origin/<branch> -- <path>`).
- **Effect:** what agents will do differently here, in plain words. Say so when it
  loosens a rule or runs a command on this device (a hook, a setting). One line is
  enough for memory files.

Then follow the table; this adds no approval step. After the update, re-read the
changed files, and propose a new session if an entry file changed: the loaded one
is still the old text. If git refuses because it would overwrite an ignored local
file, show both versions and ask. Never drop `--no-overwrite-ignore`: without it
the local file is replaced silently.

**Per-device check (the first git operation of a session):** Git settings and
hooks do not travel with a clone, so every device needs them once. Check silently:

- `git config --get pull.ff` prints `only`.
- The file that `git rev-parse --git-path hooks/pre-push` names exists, refuses
  to delete the main branch or drop commits from it, and names this repository's
  real default branch.
- Only if a `.gitattributes` holds `filter=lfs`: `git config --get filter.lfs.process`
  prints a value, and that hook runs `git lfs pre-push`.

If one fails, and `MEMORY.md` does not say the user declined it on this device ->
read `git-setup.md`, "Per-Device Setup".

### A.10 Undo, Recovery, and Leaked Secrets

Before undoing anything, recovering lost work, or handling a leaked secret ->
read `git-recovery.md`. In force before you have read it:

- **A leaked secret** (key, password, token): never repeat its value in chat, a
  commit message, or `MEMORY.md`. If it was pushed, stop and tell the user at
  once: revoke or replace it first.
- **Pushed commits** are never rewritten, and you never force-push on your own
  initiative.
- **Ask before any command that destroys uncommitted work:** `git reset --hard`,
  `git clean`, `git stash drop`.
- **A lost commit or branch:** run nothing else first; `git reflog` still has it.

### A.11 Review Before a Merge

Before asking the user to merge, locally or through a pull request, read
`git diff <target>...<branch>` in full and answer these in a few lines:

| Question | Report |
|----------|--------|
| Does the result match the request? | Anything missing, and anything nobody asked for |
| Why did each file change? | `git diff --stat <target>...<branch>`: one reason per file or group. A file without a reason leaves the branch |
| Was a test or check removed, skipped, or made easier to pass? | Name each one and why. A passing check proves nothing if it was changed to pass |
| Is there a risky part? | New packages, permissions, keys, automatic workflows, deletions: name each, or say none |
| What was not checked? | Say it plainly |

If the user cannot follow a part, explain it or propose a simpler version before
the merge. A review by another AI helps to find problems; the decision stays
with the user.

---

## Part B - Solo Mode

### B.1 Merging in Solo Mode

| Condition | Action |
|-----------|--------|
| >= 400 lines changed AND logical change complete | After commit, prompt user: create a PR or merge directly |
| Merging to `main` | Update `main` from the remote (A.9), give the review (A.11), ask once, then `git merge --no-ff <branch>` (visible merge bubble) |
| Right after the merge | Run `git diff --quiet HEAD^2 HEAD`. Exit 0: the files equal the branch already tested. Exit 1: `main` had moved, and two changes can break each other without a conflict -- run the checks again before proposing the push. If they fail, fix it or undo the merge (A.10) first |
| After merge completes | Propose pushing `main`; once it is pushed, delete the merged local branch (A.1) |

### B.2 What Solo Mode Deliberately Skips

No mandatory PR or reviewer, and no required CI checks.

### B.3 Minimum Protection for `main`

When a remote is first connected, the repository becomes public, or a second
person joins -> read `git-setup.md`, "Protecting `main`".

**Graduation rule:** if a Solo project adds a second contributor, enable Part C **before** the new contributor's first commit lands.

---

## Part C - Team Mode

### C.1 Branch Strategy: GitHub Flow

`main` is always deployable and takes no direct pushes: every change reaches it
through a Pull Request from a short-lived branch, deleted on merge.

### C.2 Branch Protection on `main`

Prompt user to configure branch protection when a remote is first connected.

| Condition | Action |
|-----------|--------|
| Remote connected AND (public repo OR GitHub Pro) | Prompt user (in their language) to configure branch protection: **Settings -> Rules -> Rulesets** -- restrict deletions, block force pushes, require a PR, require 1 approval and dismiss stale approvals when new commits are pushed, require status checks, require up-to-date branches, and leave the bypass list empty |
| Second contributor joining | Protection must be enabled **before** their first commit |
| Private repository on GitHub Free | Rulesets are not available: recommend a paid plan, because hooks do not cover every contributor's machine. Until then, use the guards in `git-setup.md`, "Protecting `main`" |

### C.3 Team Mode PR Rules

| Condition | Action |
|-----------|--------|
| Logical change complete, whatever its size | After commit, give the review (A.11) and propose a Pull Request |
| PR ready to merge | Require at least **1 approving review** from a person. An AI review can add findings, but does not count as the approval |
| Team grows past 4 contributors | Increase required approvals to 2 |
| Author wants to merge own PR | Block unless repo has explicit "trivial-docs-self-merge" carve-out AND PR qualifies (exception: repo owner) |
