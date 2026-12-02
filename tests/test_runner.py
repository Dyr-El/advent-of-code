from pathlib import Path
from types import SimpleNamespace

import pytest

from aoc import runner


def test_default_input_and_both_parts(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    path = tmp_path / "inputs/2026/day01.txt"
    path.parent.mkdir(parents=True)
    path.write_bytes(b"fixture\r\n")

    def part1(raw: str) -> int:
        assert raw == "fixture\r\n"
        raise NotImplementedError

    def fake_import(name: str) -> SimpleNamespace:
        assert name == "aoc.y2026.day01.solution"
        return SimpleNamespace(part1=part1, part2=len)

    monkeypatch.setattr(runner, "import_module", fake_import)
    assert runner.main(["2026", "1"]) == 1
    result = capsys.readouterr()
    assert "Part 1: not implemented" in result.err
    assert "Part 2 (" in result.out
    assert " ms): 9" in result.out


@pytest.mark.parametrize("part", ["1", "2"])
def test_selected_part_and_alternative_input(part, tmp_path, monkeypatch, capsys):
    path = tmp_path / "override.txt"
    path.write_text("fixture", encoding="utf-8")
    solution = SimpleNamespace(**{f"part{part}": len})
    monkeypatch.setattr(runner, "import_module", lambda _: solution)
    assert runner.main(["2026", "2", "--part", part, "--input", str(path)]) == 0
    assert f"Part {part} (" in capsys.readouterr().out


def test_missing_input(tmp_path, capsys):
    missing: Path = tmp_path / "absent.txt"
    assert runner.main(["2026", "1", "--input", str(missing)]) == 1
    assert "Could not read input" in capsys.readouterr().err


def test_missing_solution(capsys):
    assert runner.main(["2015", "1"]) == 1
    assert "No solution module" in capsys.readouterr().err


def test_import_error_is_not_swallowed(monkeypatch):
    def broken_import(name: str) -> None:
        raise ModuleNotFoundError(name, name="missing_dependency")

    monkeypatch.setattr(runner, "import_module", broken_import)
    with pytest.raises(ModuleNotFoundError, match="aoc.y2026.day01.solution"):
        runner.main(["2026", "1"])
