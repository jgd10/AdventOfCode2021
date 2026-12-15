from aoc import InputType, parse_file


def part1(input_: InputType) -> int:
    data = parse_file(input_)
    fish = [int(f) for f in data[0].split(',')]
    current_day = 0
    while current_day < 80:
        new_fish_list = []
        for f in fish:
            if f == 0:
                new_fish_list.append(8)
                f = 6
            else:
                f -= 1
            new_fish_list.append(f)
        fish = new_fish_list
        current_day += 1 
    return len(fish)


def part2(input_: InputType) -> int:
    data = parse_file(input_)
    fish = [int(f) for f in data[0].split(',')]
    fish_counts = {}
    for f in fish:
        if f not in fish_counts:
            fish_counts[f] = 0
        fish_counts[f] += 1
    current_day = 0
    for num in range(9):
        if num not in fish_counts:
            fish_counts[num] = 0
    while current_day < 256:
        new_fish_dict = {i: 0 for i in range(9)}
        for f, count in fish_counts.items():
            if f == 0:
                new_fish_dict[8] += count
                f = 6
            else:
                f -= 1
            new_fish_dict[f] += count
        fish_counts = new_fish_dict
        current_day += 1
    return sum(fish_counts.values())


if __name__ == "__main__":
    print(f'Part 1: {part1(InputType.INPUT)}')
    print(f'Part 2: {part2(InputType.INPUT)}')
