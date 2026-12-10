"""Checking that a document's headings form an outline: no level is skipped on the way down."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Heading:
    line: int
    level: int
    title: str


def outline(text: str) -> list[Heading]:
    """The ``#``-style headings in ``text``, in order."""
    found = []
    for number, line in enumerate(text.splitlines(), start=1):
        if line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            found.append(Heading(line=number, level=level, title=line[level:].strip()))
    return found


def skips(text: str) -> list[Heading]:
    """Headings that go more than one level deeper than the heading before them."""
    bad, previous = [], 0
    for heading in outline(text):
        if previous and heading.level > previous + 1:
            bad.append(heading)
        previous = heading.level
    return bad
