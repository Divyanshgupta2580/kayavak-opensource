"""Reading Markdown as plain text: what counts as a word, and how long a file takes to read."""

from __future__ import annotations

import re
from dataclasses import dataclass

WORD = re.compile(r"[\w'’-]+")

#: Words per minute for silent reading of non-fiction, a common estimate for adults.
DEFAULT_WPM = 200


@dataclass
class Stats:
    """Counts for one Markdown file."""

    lines: int
    words: int
    headings: int

    def minutes(self, wpm: int = DEFAULT_WPM) -> float:
        """Estimated reading time in minutes, at ``wpm`` words per minute."""
        return self.words / wpm


def count(text: str) -> Stats:
    """Count lines, words and headings in Markdown ``text``."""
    lines = text.splitlines()
    headings = sum(1 for line in lines if line.startswith("#"))
    words = sum(len(WORD.findall(line.lstrip("#"))) for line in lines)
    return Stats(lines=len(lines), words=words, headings=headings)
