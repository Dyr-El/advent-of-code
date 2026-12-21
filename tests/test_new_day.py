from pathlib import Path
from shutil import copyfile

import pytest

from scripts import new_day


def test_creates_day_then_preserves_existing_files(tmp_path, monkeypatch):
    rust_src = tmp_path / "rust/src"
    rust_src.mkdir(parents=True)
    copyfile(Path(new_day.ROOT) / "rust/src/main.rs", rust_src / "main.rs")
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

    existing = [
        day / "solution.py",
        day / "test_solution.py",
        day / "notes.md",
        rust_src / "y2027/day03.rs",
        tmp_path / "elixir/lib/aoc/y2027/day03.ex",
        tmp_path / "elixir/test/aoc/y2027/day03_test.exs",
    ]
    for path in existing:
        assert path.is_file()
        path.write_text(path.name, encoding="utf-8")
    (day / "__init__.py").unlink()
    assert new_day.main(["2027", "3"]) == 0
    assert (day / "__init__.py").is_file()
    assert [path.read_text(encoding="utf-8") for path in existing] == [
        path.name for path in existing
    ]
    assert (rust_src / "lib.rs").read_text() == "pub mod y2027;\n"
    assert (rust_src / "y2027.rs").read_text() == "pub mod day03;\n"
    assert (rust_src / "main.rs").read_text().count("(2027, 3) =>") == 1


@pytest.mark.parametrize(
    "args", [["2014", "1"], ["2026", "0"], ["2026", "26"], ["2026", "bad"]]
)
def test_invalid_date(args, tmp_path, monkeypatch):
    monkeypatch.setattr(new_day, "ROOT", tmp_path)
    with pytest.raises(SystemExit) as error:
        new_day.main(args)
    assert error.value.code == 2
    assert list(tmp_path.iterdir()) == []
