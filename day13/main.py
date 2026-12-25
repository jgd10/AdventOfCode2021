from dataclasses import dataclass
from aoc import InputType, parse_file, Point, timer, visualise, AOC_BLUE_RGB, AOC_GOLD_RGB
import paintbychar as pbc


@dataclass(frozen=True)
class Fold:
    axis: str
    value: int

    @classmethod
    def from_equation(cls, eqn: str):
        axis, num = eqn.split('=')
        return cls(axis.lower(), int(num))
    
    def apply(self, points: dict[Point, int]) -> dict[Point, int]:
        if self.axis == 'x':
            points_to_fold = [p for p, v in points.items() if p.x > 
                              self.value and v > 0]
            new = [Point(self.value + self.value-p.x, p.y) for p in 
                   points_to_fold]
        elif self.axis == 'y':
            points_to_fold = [p for p, v in points.items() if p.y > 
                              self.value and v > 0]
            new = [Point(p.x, self.value - (p.y - self.value)) for p in
                   points_to_fold]
        else:
            raise ValueError
        for p1 in points_to_fold:
            points[p1] = 0
        for p2 in new:
            if p2 not in points:
                points[p2] = 0
            points[p2] += 1
        return points
        
@timer()
def part1(input_: InputType) -> int:
    data = parse_file(input_)
    page = {}
    folds = []
    for row in data:
        if ',' in row:
            xs, ys = row.split(',')
            p = Point(int(xs), int(ys))
            page[p] = 1
        elif '=' in row:
            _, _, eqn = row.split(' ')
            folds.append(Fold.from_equation(eqn))
    folds[0].apply(page)
    return len({pg for pg, v in page.items() if v > 0})


@timer()
def part2(input_: InputType) -> int:
    data = parse_file(input_)
    page = {}
    folds = []
    for row in data:
        if ',' in row:
            xs, ys = row.split(',')
            p = Point(int(xs), int(ys))
            page[p] = 1
        elif '=' in row:
            _, _, eqn = row.split(' ')
            folds.append(Fold.from_equation(eqn))
    for fold in folds:
        page = fold.apply(page)
    string = visualise({p: '#' if v>0 else '.' for p, v in page.items() if v
                        > 0})
    img = pbc.paint(string, value_colors={'.': AOC_BLUE_RGB, '#': AOC_GOLD_RGB})
    pbc.save_image(img, 'Part2.png')
    return string


if __name__ == "__main__":
    print(f'Part 1: {part1(InputType.INPUT)}')
    print(f'Part 2: \n{part2(InputType.INPUT)}')
