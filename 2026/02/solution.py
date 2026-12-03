from typing import Any, Counter

waypoints = "roygbv"


def part_1() -> Any:
    program = open("input.txt").read().strip()
    n = len(waypoints)

    return sum(
        (waypoints.index(b) - waypoints.index(a)) % n or n
        for a, b in zip(waypoints[0] + program, program)
    )


def part_2() -> Any:
    program = open("input.txt").read().strip()
    n = len(waypoints)

    left = Counter(waypoints.index(c) for c in program)

    pos = total = 0
    for _ in program:
        d = next(d for d in range(n, 0, -1) if left[(pos + d) % n])
        pos = (pos + d) % n
        left[pos] -= 1
        total += d

    return total
