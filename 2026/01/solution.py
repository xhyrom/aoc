from collections import Counter
from functools import reduce
from typing import Any


def part_1() -> Any:
    ids = Counter([int(line.strip()) for line in open("input.txt").read().splitlines()])

    return reduce(lambda x, y: x * y, [x[0] for x in ids.most_common(3)])


def part_2() -> Any:
    ids = Counter([int(line.strip()) for line in open("input.txt").read().splitlines()])

    return reduce(
        lambda x, y: x * y, [x[0] for x in sorted(ids.items(), key=lambda x: x[1])[:3]]
    )
