from kaya.links import broken, find


def test_finds_links_with_line_numbers():
    links = find("intro\nsee [the guide](docs/guide.md) and [site](https://kayavak.com)\n")
    assert [(link.line, link.target) for link in links] == [(2, "docs/guide.md"), (2, "https://kayavak.com")]


def test_external_links_are_not_checked(tmp_path):
    page = tmp_path / "page.md"
    page.write_text("[a](https://example.com) [b](mailto:a@example.com) [c](#top)\n")
    assert broken(page) == []


def test_missing_local_file_is_reported(tmp_path):
    (tmp_path / "here.md").write_text("ok")
    page = tmp_path / "page.md"
    page.write_text("[ok](here.md) [gone](missing.md#part)\n")
    assert [link.target for link in broken(page)] == ["missing.md#part"]
