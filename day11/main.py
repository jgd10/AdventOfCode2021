from dataclasses import dataclass
from aoc import (InputType, parse_file, timer, Point, visualise, 
                 create_mp4_from_images)
import paintbychar as pbc
from pathlib import Path


def reverse_after_zero(d: dict) -> dict:
    other_keys = [k for k in d if k != '0']
    reversed_values = [d[k] for k in reversed(other_keys)]

    result = dict(d)
    for k, v in zip(other_keys, reversed_values):
        result[k] = v
    return result


@dataclass
class Cave:
    octopuses: dict[Point, int]
    points: set[Point]
    
    def visualise(self, id_: int = 0):
        cmap = pbc.get_colormap_dict('inferno_r')
        cmap = reverse_after_zero(cmap)
        string = visualise({k: f'{v}' for k, v in self.octopuses.items()})
        img = pbc.paint(string, value_colors=cmap)
        img = pbc.add_colorbar(img, value_colors=cmap, 
                              orientation='horizontal', 
                         position='bottom')
        pbc.save_image(img, Path(f'./dataviz/cave_{id_:004}.png'))
        
    @classmethod
    def from_rows(cls, rows: list[str]):
        octopuses = {}
        points = set()
        for j, row in enumerate(rows):
            for i, c in enumerate(row):
                p = Point(i, j)
                octopuses[p] = int(c)
                points.add(Point(i, j))
        return cls(octopuses, points)

    def increment_once(self):
        for k in self.points:
            self.octopuses[k] += 1

    def elapse(self, steps: int = 100):
        flashes = 0
        for t in range(steps):
            self.increment_once()
            flashes += self.check_for_flashes()
        return flashes
    
    def elapse_until_all_flash(self):
        t = 0
        while sum(self.octopuses.values()) > 0:
            self.visualise(t)
            self.increment_once()
            self.check_for_flashes()
            t += 1
        self.visualise(t)
        create_mp4_from_images([p for p in Path('./dataviz/').glob(
            '*.png')], './dataviz/animation.mp4', duration=100)
        return t

    def check_for_flashes(self):
        flashes = 0
        flashed = {k for k, v in self.octopuses.items() if v > 9}
        while flashed:
            flashes += 1
            p = flashed.pop()
            self.octopuses[p] = 0
            for n in p.all_neighbors:
                if n in self.octopuses and self.octopuses[n] > 0:
                    self.octopuses[n] += 1
                    if self.octopuses[n] > 9:
                        flashed.add(n)
        return flashes


@timer()
def part1(input_: InputType) -> int:
    data = parse_file(input_)
    cave = Cave.from_rows(data)
    return cave.elapse(100)


@timer()
def part2(input_: InputType) -> int:
    data = parse_file(input_)
    cave = Cave.from_rows(data)
    return cave.elapse_until_all_flash()


if __name__ == "__main__":
    print(f'Part 1: {part1(InputType.INPUT)}')
    print(f'Part 2: {part2(InputType.INPUT)}')