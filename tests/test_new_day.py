import pytest

from scripts import new_day


def test_creates_day_then_preserves_existing_files(tmp_path, monkeypatch):
    monkeypatch.setattr(new_day, "ROOT", tmp_path)
    assert new_day.main(["2027", "3"]) == 0
    day = tmp_path / "aoc/y2027/day03"
    assert {path.name for path in day.iterdir()} == {
        "__init__.py",
        "solution.py",
        "test_solution.py",
        "notes.md",
    }
    assert (day.parent / "__init__.py").is_file()
    assert list((tmp_path / "inputs/2027").iterdir()) == []
    namespace = {}
    exec((day / "solution.py").read_text(encoding="utf-8"), namespace)
    for name in ("part1", "part2"):
        with pytest.raises(NotImplementedError):
            namespace[name]("fixture")

    existing = [day / name for name in ("solution.py", "test_solution.py", "notes.md")]
    for path in existing:
        path.write_text(path.name, encoding="utf-8")
    (day / "__init__.py").unlink()
    assert new_day.main(["2027", "3"]) == 0
    assert (day / "__init__.py").is_file()
    assert [path.read_text(encoding="utf-8") for path in existing] == [
        path.name for path in existing
    ]


@pytest.mark.parametrize(
    "args", [["2014", "1"], ["2026", "0"], ["2026", "26"], ["2026", "bad"]]
)
def test_invalid_date(args, tmp_path, monkeypatch):
    monkeypatch.setattr(new_day, "ROOT", tmp_path)
    with pytest.raises(SystemExit) as error:
        new_day.main(args)
    assert error.value.code == 2
    assert list(tmp_path.iterdir()) == []
