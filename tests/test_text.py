from kaya.text import count


def test_counts_lines_words_and_headings():
    s = count("# Title\n\nTwo words.\n")
    assert (s.lines, s.words, s.headings) == (3, 3, 1)


def test_hyphens_and_apostrophes_stay_in_one_word():
    assert count("well-known isn't it").words == 3


def test_reading_time_uses_words_per_minute():
    s = count("word " * 400)
    assert s.minutes() == 2.0
    assert s.minutes(wpm=100) == 4.0
