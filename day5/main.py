from aoc import (parse_file, Point, InputType, visualise, AOC_GOLD_RGB, 
                 AOC_RED_RGB, AOC_BLUE_RGB, AOC_GREEN_RGB)
from dataclasses import dataclass
from pathlib import Path
import paintbychar as pbc


@dataclass(frozen=True)
class Line:
    point1: Point
    point2: Point

    def get_points_on_line(self, allow_diagonals: bool = True):
        xmin = min(self.point1.x, self.point2.x)
        xmax = max(self.point1.x, self.point2.x)
        ymin = min(self.point1.y, self.point2.y)
        ymax = max(self.point1.y, self.point2.y)
        points = set()
        if xmin == xmax:  # vertical
            points = {Point(xmin, y) for y in range(ymin, ymax+1)}
        elif ymin == ymax:
            points = {Point(x, ymin) for x in range(xmin, xmax + 1)}
        if allow_diagonals and xmin != xmax and ymin != ymax:
            points = {self.point1, self.point2}
            unit_vector = Point(
                -(self.point1.x - self.point2.x) //abs((self.point1.x - 
                                                        self.point2.x)),
                -(self.point1.y - self.point2.y) // abs((self.point1.y -
                                                         self.point2.y))
            )
            p = self.point1
            for i in range(xmin, xmax):
                p = p.add(unit_vector)
                points.add(p)    
            
        return points
    

@dataclass
class Grid:
    lines: list[Line]

    def fill_points(self, diag: bool = True):
        points = {}
        for line in self.lines:
            for p in line.get_points_on_line(allow_diagonals=diag):
                if p not in points:
                    points[p] = 0
                points[p] += 1
        return points

    def get_overlaps(self, diag: bool = True):
        points = self.fill_points(diag)
        string = visualise({p: f'{c}' for p, c in points.items()})
        img = pbc.paint(string, value_colors={'.': AOC_BLUE_RGB, 
                                              '1': AOC_GOLD_RGB, 
                                              '2': AOC_RED_RGB,
                                              '3': AOC_RED_RGB,
                                              '4': AOC_RED_RGB,
                                              '5': AOC_RED_RGB})
        pbc.save_image(img, Path(f'./dataviz/overlaps{len(points)}.png'))
        return len({p for p, c in points.items() if c>1})




def parse(input_type: InputType):
    data = parse_file(input_type)
    lines = []
    for row in data:
        start, end = row.split(' -> ')
        points = []
        for p in [start, end]:
            vals = [int(s) for s in p.split(',')]
            points.append(Point(*vals))
        line = Line(points[0], points[1])
        lines.append(line)
    return Grid(lines)


def part1(input_type: InputType):
    grid = parse(input_type)
    print(f'Part 1: {grid.get_overlaps(diag=False)}')


def part2(input_type: InputType):
    grid = parse(input_type)
    print(f'Part 2: {grid.get_overlaps(diag=True)}')

if __name__ == '__main__':
    part1(InputType.EXAMPLE)
    part2(InputType.EXAMPLE)
