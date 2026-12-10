# kaya

> **This is a practice project.** It belongs to the *Contributing to Open Source* shelf on
> [kayavak.com](https://kayavak.com/open-source/first-contribution/), and exists so you can practise both sides of
> open source, as a contributor and as a maintainer, on a real project with real issues, reviews and checks.
> Pull requests here are welcome as practice: bots check every one, and the maintainer reviews some of them.
> **It isn't a place to earn real contributions.** When you're ready, the book lists projects that are asking for help,
> by language and field.

`kaya` is a small command-line tool with three checks for Markdown files, specified once in [spec/](spec/) and
implemented in several languages:

```text
$ kaya stats README.md
README.md: 71 lines, 492 words, 7 headings, 2.5 min at 200 words a minute

$ kaya links docs/*.md
docs/usage.md:12: no such file: install.md

$ kaya headings docs/usage.md
Headings form an outline.
```

## What's here

| Folder | What it is | Arrives with |
|---|---|---|
| [spec/](spec/) | The behaviour, as conformance cases every implementation must pass | Book 1 |
| [python/](python/) | The Python implementation, with Click | Book 1 |
| [rfcs/](rfcs/) | Proposals for larger changes | Book 1 |
| `java/`, `js/`, `go/`, `rust/`, `c/` | The same tool in other languages and build systems | the shelf's language books |
| `docs/` | Usage documentation, and its translations | Book 1, and the documentation and translation book |

The shelf's later books add an implementation each, with that ecosystem's build, test and release tools, so the same
project shows how contributing differs between Python, Java, JavaScript, Go, Rust and C, and what stays the same.

## Install (Python)

You need Python 3.10 or later.

```text
git clone https://github.com/YOUR-NAME/kayavak-opensource.git   # your fork
cd kayavak-opensource/python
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
