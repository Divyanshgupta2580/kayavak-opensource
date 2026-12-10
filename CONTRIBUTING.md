# Contributing to kaya

Thank you for helping. This is a **practice project** for the *Contributing to Open Source* shelf on kayavak.com, so
everything here is meant to be tried: reporting, fixing, reviewing and triaging. The rules below are the same ones a
well-run project would have, kept short.

## Before you start

1. **Find or open an issue.** Except for typos and small documentation fixes, every pull request starts from an issue
   that a maintainer has agreed to. `good first issue` means small and agreed; `help wanted` means the design needs
   discussing first.
2. **Say you're working on it** with a comment on the issue: what you'll change, in a sentence. Several readers may
   practise on the same issue, and that's fine here; on a real project, check that nobody else has claimed it.
3. **Security problems** are never reported in public issues: see [SECURITY.md](SECURITY.md).

## Setting up

```text
git clone https://github.com/YOUR-NAME/kayavak-opensource.git
cd kayavak-opensource
git remote add upstream https://github.com/k3nme-labs/kayavak-opensource.git
cd python
python -m venv .venv && . .venv/bin/activate
pip install -e . pytest ruff
pytest && ruff check . && ruff format --check .
```

## Making a change

- One branch per change, started from the latest `upstream/main`.
- Add or change a **test** with every code change: a test that fails before your change and passes after it.
- **Behaviour lives in the specification.** If your change alters what kaya reports, change or add a conformance case
  in `spec/cases/` in the same pull request (and flip an `"open"` case to `"pass"` when you fix it). Every
  implementation runs those cases.
- **Larger changes** (a new command, a change to the specification for every language, a change to how the project is
  run) start with an RFC: see [rfcs/](rfcs/).
- Add a line to **CHANGES.md** under "Unreleased" for anything a user would notice.
- **Sign off** every commit (`git commit -s`): it adds `Signed-off-by: Your Name <you@example.com>`, your statement
  under the [Developer Certificate of Origin](https://developercertificate.org/) that you may contribute the change.
- Commit messages: a subject of about 50 characters in the imperative ("Count words outside code blocks only"), a
  blank line, then why the change was needed.

## The pull request

- Fill in the template: what changed, why, and `Fixes #N` for the issue.
- Keep it small: one issue per pull request. Large changes are hard to review.
- A bot posts a checklist on every pull request (tests, changelog, sign-off, issue link, size) and the tests run on
  Python 3.10 to 3.13. Fix what it flags; you don't need to wait for a person to tell you.
- The maintainer reviews some practice pull requests. Answer review comments, push fixes to the same branch, and say
  when it's ready again.

## Reviewing

You can review any open pull request, and you should try: run it, test an edge case, and leave a comment that says what
you checked. Reviewing is half of open source, and the book's chapter on code review explains how.
