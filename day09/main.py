from aoc import InputType, parse_file, Point, timer, visualise
from dataclasses import dataclass
import paintbychar as pbc


@dataclass
class HeightMap:
    tiles: dict[Point, int]
    
    def find_low_points(self):
        low_points = set()
        for p, v in self.tiles.items():
            neighbors = {i for i in p.immediate_neighbors if i in self.tiles}
            if all(v < self.tiles[n] for n in neighbors):
                low_points.add(p)
        return low_points
    
    def visualise(self):
        string = visualise({k: str(v) for k, v in self.tiles.items()})
        img = pbc.paint(string, preset='viridis')
        img = pbc.add_colorbar(img, preset='viridis', 
                               orientation='horizontal', position='bottom')
        pbc.save_image(img, f'./dataviz/height_map_{len(self.tiles)}.png')

    def total_risk_level(self):
        total = 0
        for low_point in self.find_low_points():
            total += self.tiles[low_point] + 1
        return total
    
    def expand_low_point(self, point: Point):
        queue = {point}
        visited = set()
        while queue:
            current = queue.pop()
            ns = {n for n in current.immediate_neighbors 
                         if n in self.tiles 
                         and self.tiles[n] != 9 
                         and n not in visited}
            queue.update(ns)
            visited.add(current)
        return visited
    
    def find_basins(self):
        basins = []
        queue = self.find_low_points()
        for point in queue:
            basin = self.expand_low_point(point)
            basins.append(basin)
        return basins


def parse(data: list[str]) -> HeightMap:
    tiles = {}
    for j, row in enumerate(data):
        for i, c in enumerate(row):
            p = Point(i, j)
            tiles[p] = int(c)
    return HeightMap(tiles)


@timer()
def part1(input_: InputType) -> int:
    data = parse_file(input_)
    hm = parse(data)
    hm.visualise()
    return hm.total_risk_level()


@timer()
def part2(input_: InputType) -> int:
    data = parse_file(input_)
    hm = parse(data)
    basins = hm.find_basins()
    basins = sorted(basins, key=len, reverse=True)
    return len(basins[0])*len(basins[1])*len(basins[2])


if __name__ == "__main__":
    print(f'Part 1: {part1(InputType.EXAMPLE)}')
    print(f'Part 2: {part2(InputType.INPUT)}')
