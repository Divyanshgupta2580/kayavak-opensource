# The kaya specification

kaya is one tool with several implementations, one per language, added as the *Contributing to Open Source* shelf grows.
They must all behave the same, so the behaviour is written down once, here, as **conformance cases**: Markdown inputs
with the exact results every implementation must give. Each implementation's test suite runs every file in
[cases/](cases/).

A case is a JSON file:

```json
{
  "name": "headings inside a code block are not headings",
  "input": "# Title\n```\n# not a heading\n```\n",
  "stats": {"lines": 4, "words": 1, "headings": 1},
  "headings": [{"line": 1, "level": 1, "title": "Title"}],
  "skips": [],
  "links": []
}
```

Any of `stats`, `headings`, `skips` and `links` may be left out; an implementation checks the ones present.
A case whose `status` is `"open"` describes behaviour that isn't implemented yet: a known bug or an agreed feature,
linked to its issue. Implementations skip open cases, and a pull request that fixes the issue flips the case to
`"pass"` in the same change, in every language at once. That's how a polyglot project keeps its implementations honest.

Changing behaviour means changing a case, which needs an issue first; larger changes need an RFC ([../rfcs/](../rfcs/)).
