"""Finding links in Markdown and checking the ones that point at local files."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


@dataclass
class Link:
    """One Markdown link: where it is and where it goes."""

    line: int
    text: str
    target: str

    @property
    def is_external(self) -> bool:
        return "://" in self.target or self.target.startswith("mailto:")


def find(text: str) -> list[Link]:
    """Every ``[text](target)`` link in ``text``, with its line number (from 1)."""
    found = []
    for number, line in enumerate(text.splitlines(), start=1):
        for match in LINK.finditer(line):
            found.append(Link(line=number, text=match.group(1), target=match.group(2)))
    return found


def broken(path: Path) -> list[Link]:
    """Links in the file at ``path`` that point at a local file that doesn't exist.

    External links (``https://...``, ``mailto:``) and links to a heading in the same
    file (``#section``) aren't checked: this needs no network.
    """
    bad = []
    for link in find(path.read_text(encoding="utf-8")):
        if link.is_external or link.target.startswith("#"):
            continue
        target = link.target.split("#", 1)[0]
        if not (path.parent / target).exists():
            bad.append(link)
    return bad
