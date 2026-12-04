from pathlib import Path

import day02.day02 as day02


def test_generate_distance_matrix_has_expected_circular_distances() -> None:
    distances = day02.generate_distance_matrix()

    assert len(distances) == 36
    assert distances[("r", "o")] == 1
    assert distances[("r", "r")] == 6
    assert distances[("o", "r")] == 5
    assert distances[("v", "r")] == 1


def test_get_input_file_points_to_day02_input() -> None:
    assert day02.get_input_file() == Path(day02.__file__).with_name("input.txt")


def test_generate_longest_path_rybryb() -> None:
    assert day02.generate_longest_path("rybryb") == "rrbbyy"


def test_generate_longest_path_vrvbvg() -> None:
    assert day02.generate_longest_path("vrvbvg") == "rvvvbg"


def test_groovyyoyo_longest_path_has_distance_55() -> None:
    longest_path = day02.generate_longest_path("groovyyoyo")
    distances = day02.generate_distance_matrix()

    assert day02.calculate_distance(distances, longest_path) == 55


def test_roygbv_repeated_longest_path_has_distance_103() -> None:
    longest_path = day02.generate_longest_path("roygbvroygbvroygbv")
    distances = day02.generate_distance_matrix()

    assert day02.calculate_distance(distances, longest_path) == 103


def test_main_reads_input_and_prints_distance(
    tmp_path: Path, monkeypatch, capsys
) -> None:
    input_file = tmp_path / "input.txt"
    input_file.write_text("rybryb", encoding="utf-8")
    monkeypatch.setattr(day02, "get_input_file", lambda: input_file)

    day02.main()

    assert capsys.readouterr().out == (
        "Total distance: 16\n"
        "Total distance of longest path: 32\n"
    )
