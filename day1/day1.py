from collections import Counter
from math import prod
from pathlib import Path

from utils.read_file import read_file_by_line

PATH = Path(__file__).parent
INPUT = PATH / "input.txt"
EXAMPLE = PATH / "example.txt"

EXPECTED_1 = 186276
EXPECTED_2 = 193050


def ranked_ids(ids: list[int]) -> list[int]:
    return [id_ for id_, _ in Counter(ids).most_common()]


def part1(ids: list[int]) -> int:
    top3 = ranked_ids(ids)[:3]
    result = prod(top3)
    return result


def part2(ids: list[int]) -> int:
    bottom3 = ranked_ids(ids)[-3:]
    result = prod(bottom3)
    return result


def main() -> None:
    example = read_file_by_line(EXAMPLE, int)
    assert part1(example) == EXPECTED_1, (
        f"expected: {EXPECTED_1}, got: {part1(example)}"
    )
    assert part2(example) == EXPECTED_2, (
        f"expected: {EXPECTED_2}, got: {part2(example)}"
    )

    lines = read_file_by_line(INPUT, int)
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))


if __name__ == "__main__":
    main()
