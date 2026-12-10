from kaya.headings import outline, skips


def test_outline_reads_levels_and_titles():
    assert [(h.level, h.title) for h in outline("# A\n## B\n### C\n")] == [(1, "A"), (2, "B"), (3, "C")]


def test_skipping_a_level_is_reported():
    assert [h.title for h in skips("# A\n### C\n## B\n")] == ["C"]


def test_going_back_up_is_fine():
    assert skips("# A\n## B\n### C\n# D\n## E\n") == []
