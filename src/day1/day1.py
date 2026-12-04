"""
Solution for Advent of Code Day 1
input: https://adventofcode.com/2026/day/1/input
puzzle: https://adventofcode.com/2026/day/1/
"""

from collections import Counter  # this is cursed wtf there's an inbuilt solution!?
from math import prod as product  # multiply a list together
from pathlib import Path


def get_input_file() -> Path:
    return Path(__file__).with_name("input.txt")


def read_input(file_path: str | Path) -> list[str]:
    with Path(file_path).open("r", encoding="utf-8") as file:
        return file.readlines()


def most_3_common_iter_mult(counters: Counter[int]) -> int:
    """
    Get the most common elements from the counter and multiply them together.
    """
    most_common = counters.most_common(3)
    values = [value for value, _ in most_common]
    return product(values)


def least_3_common_iter_mult(counters: Counter[int]) -> int:
    """
    Get the least common elements from the counter and multiply them together.
    """
    least_common = counters.most_common()[:-4:-1]
    values = [value for value, _ in least_common]
    return product(values)


def main(input_file: str | Path | None = None) -> None:
    file_path = get_input_file() if input_file is None else input_file
    lines = read_input(file_path)
    counters = Counter(int(line.strip()) for line in lines)
    print("Most common multiplied:", most_3_common_iter_mult(counters))
    print("Least common multiplied:", least_3_common_iter_mult(counters))


if __name__ == "__main__":  # pragma: no cover
    main()
