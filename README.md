# kaya

> **This is a practice project.** It belongs to the *Contributing to Open Source* shelf on
> [kayavak.com](https://kayavak.com/open-source/first-contribution/), and exists so you can practise both sides of
> open source, as a contributor and as a maintainer, on a real project with real issues, reviews and checks.
> Pull requests here are welcome as practice: bots check every one, and the maintainer reviews some of them.
> **It isn't a place to earn real contributions.** When you're ready, the book lists projects that are asking for help,
> by language and field.

`kaya` is a small command-line tool with three checks for Markdown files:

```text
$ kaya stats README.md
README.md: 71 lines, 492 words, 7 headings, 2.5 min at 200 words a minute

$ kaya links docs/*.md
docs/usage.md:12: no such file: install.md

$ kaya headings docs/usage.md
Headings form an outline.
```

## Install

You need Python 3.10 or later.

```text
git clone https://github.com/YOUR-NAME/kayavak-opensource.git   # your fork
cd kayavak-opensource
python -m venv .venv && . .venv/bin/activate                   # on Windows: .venv\Scripts\activate
pip install -e . pytest
pytest
```

## Usage

See [docs/usage.md](docs/usage.md).

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Issues labelled `good first issue` are small and agreed; `help wanted`
issues need a design discussion first. Every pull request gets an automatic checklist, and tests run on Python 3.10 to
3.13.

## How this project is run

See [GOVERNANCE.md](GOVERNANCE.md): one maintainer, decisions in public issues, and bots for the repetitive checks.

## Licence

MIT. See [LICENSE](LICENSE). By contributing, you license your contribution under the same terms.
