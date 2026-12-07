from pathlib import Path

import pytest

import utils


def test_parse_lines():
    assert utils.parse_lines(int, "1\n2\n3") == [1, 2, 3]
    assert utils.parse_lines(str.upper, "hello\nworld") == ["HELLO", "WORLD"]


def test_read_input(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    resources_dir = tmp_path / "resources"
    resources_dir.mkdir()
    test_file = resources_dir / "1.txt"
    test_file.write_text("test content")

    monkeypatch.chdir(tmp_path)
    content = utils.read_input(1)
    assert content == "test content"


class TestPoint:
    def test_parse(self):
        assert utils.Point.parse("1,2") == utils.Point(1, 2)

    def test_add(self):
        assert utils.Point(1, 2) + utils.Point(3, 4) == utils.Point(4, 6)

    def test_div(self):
        assert utils.Point(2, 5) // 2 == utils.Point(1, 2)

    def test_mod(self):
        assert utils.Point(2, 5) % 2 == utils.Point(0, 1)

    def test_divmod(self):
        assert divmod(utils.Point(2, 5), 2) == (utils.Point(1, 2), utils.Point(0, 1))

    def test_str(self):
        assert str(utils.Point(1, 2)) == "1,2"
