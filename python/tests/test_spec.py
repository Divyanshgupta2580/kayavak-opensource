"""Run every conformance case in ../spec/cases against the Python implementation."""

import json
from pathlib import Path

import pytest

from kaya.headings import outline, skips
from kaya.links import find
from kaya.text import count

CASES = sorted((Path(__file__).parents[2] / "spec" / "cases").glob("*.json"))


@pytest.mark.parametrize("path", CASES, ids=[p.stem for p in CASES])
def test_case(path):
    case = json.loads(path.read_text(encoding="utf-8"))
    if case.get("status") == "open":
        pytest.skip(f"open: {case.get('issue', case['name'])}")
    text = case["input"]
    if "stats" in case:
        s = count(text)
        assert {"lines": s.lines, "words": s.words, "headings": s.headings} == case["stats"]
    if "headings" in case:
        assert [{"line": h.line, "level": h.level, "title": h.title} for h in outline(text)] == case["headings"]
    if "skips" in case:
        assert [{"line": h.line, "level": h.level, "title": h.title} for h in skips(text)] == case["skips"]
    if "links" in case:
        assert [{"line": link.line, "text": link.text, "target": link.target} for link in find(text)] == case["links"]
