from collections import Counter
from aoc import InputType, parse_file
from functools import lru_cache


def dist_to(coord: int, crabs: list[int]):
    total = 0
    for crab in crabs:
        total += abs(crab-coord)
    return total


@lru_cache(maxsize=None)
def fuel_cost_to_cover(distance: int):
    return sum(i+1 for i in range(distance))


def dist_to_2(coord: int, crabs: dict[int, int]):
    total = 0
    for crab, count in crabs.items():
        total += fuel_cost_to_cover(abs(crab-coord))*count
    return total


def part1(input_: InputType) -> int:
    data = parse_file(input_)
    crabs = [int(i) for i in data[0].split(',')]
    crabs = sorted(crabs)
    return dist_to(crabs[len(crabs)//2], crabs)

def part2(input_: InputType) -> int:
    data = parse_file(input_)
    crabs = [int(i) for i in data[0].split(',')]
    counts = dict(Counter(crabs))
    min_dist = 99999999999
    max_v = max(counts.keys())
    for i in range(0, max_v):
        min_dist = min(dist_to_2(i, counts), min_dist)
    return min_dist


if __name__ == "__main__":
    print(f'Part 1: {part1(InputType.INPUT)}')
    print(f'Part 2: {part2(InputType.INPUT)}')
