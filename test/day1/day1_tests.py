import runpy
from collections import Counter
from pathlib import Path

import day1.day1 as day1


def test_get_input_file_points_to_day1_input() -> None:
    assert day1.get_input_file() == Path(day1.__file__).with_name("input.txt")


def test_read_input_reads_lines(tmp_path: Path) -> None:
    input_file = tmp_path / "input.txt"
    input_file.write_text("1\n 2 \n", encoding="utf-8")

    assert day1.read_input(input_file) == ["1\n", " 2 \n"]


def test_most_3_common_iter_mult() -> None:
    counters = Counter({2: 5, 3: 4, 7: 3, 5: 1})

    assert day1.most_3_common_iter_mult(counters) == 42


def test_least_3_common_iter_mult() -> None:
    counters = Counter({2: 5, 3: 4, 7: 3, 5: 1})

    assert day1.least_3_common_iter_mult(counters) == 105


def test_main_uses_given_input_file(tmp_path: Path, capsys) -> None:
    input_file = tmp_path / "input.txt"
    input_file.write_text("1\n1\n1\n1\n2\n2\n2\n3\n3\n4\n", encoding="utf-8")

    day1.main(input_file)

    assert capsys.readouterr().out == (
        "Most common multiplied: 6\nLeast common multiplied: 24\n"
    )


def test_main_uses_default_input_file_when_not_given(
    tmp_path: Path, monkeypatch, capsys
) -> None:
    input_file = tmp_path / "input.txt"
    input_file.write_text("1\n1\n1\n1\n2\n2\n2\n3\n3\n4\n", encoding="utf-8")
    monkeypatch.setattr(day1, "get_input_file", lambda: input_file)

    day1.main()

    assert capsys.readouterr().out == (
        "Most common multiplied: 6\nLeast common multiplied: 24\n"
    )


def test_script_entrypoint_runs() -> None:
    runpy.run_path(day1.__file__, run_name="__main__")
