from dataclasses import dataclass
from aoc import InputType, parse_file, timer
from functools import cache


@dataclass(frozen=True)
class Cave:
    name: str
    neighbors: frozenset[str]
    
    def __repr__(self):
        return f'Cave: {self.name} - {'-'.join([n for n in self.neighbors])}'
    
    @property
    def is_small(self):
        return self.name.islower()
    
    @property
    def is_big(self):
        return self.name.isupper()
    
    @property
    def is_start(self):
        return self.name == 'start'
    
    @property
    def is_end(self):
        return self.name == 'end'


@dataclass
class CaveSystem:
    caves: dict[str, Cave]
    visited: set[Cave] = None
    small_twice: set[Cave] = None
    
    @classmethod
    def from_rows(cls, rows: list[str]):
        caves = {c: set() for row in rows for c in row.split('-')}
        for row in rows:
            c1, c2 = row.split('-')
            caves[c1].add(c2)
            caves[c2].add(c1)
        all_caves = {}
        for cave, conns in caves.items():
            cc = Cave(cave, frozenset(conns))
            all_caves[cave] = cc
        return cls(all_caves)
    
    def dfs(self, cave: Cave):
        if cave.is_end:
            return 1
        
        if cave.is_small:
            self.visited.add(cave)

        routes = 0
        for n in cave.neighbors:
            new = self.caves[n]
            if new.is_small and new in self.visited:
                continue
            routes += self.dfs(new)
        if cave.is_small:
            self.visited.remove(cave)
        return routes

    def dfs2(
            self,
            cave: Cave,
            visited: frozenset[Cave] = frozenset(),
            used_double: bool = False,
    ) -> int:
        if cave.is_end:
            return 1

        if cave.is_small:
            if cave in visited:
                if used_double or cave.is_start:
                    return 0
                used_double = True
            visited = visited | {cave}

        return sum(
            self.dfs2(self.caves[name], visited, used_double)
            for name in cave.neighbors
        )
        
        
    
@timer()
def part1(input_: InputType) -> int:
    data = parse_file(input_)
    cs = CaveSystem.from_rows(data)
    start = cs.caves['start']
    cs.visited = set()
    total = cs.dfs(start)
    return total


@timer()
def part2(input_: InputType) -> int:
    data = parse_file(input_)
    cs = CaveSystem.from_rows(data)
    start = cs.caves['start']
    cs.visited = set()
    total = cs.dfs2(start)

    return total


if __name__ == "__main__":
    print(f'Part 1: {part1(InputType.INPUT)}')
    print(f'Part 2: {part2(InputType.INPUT)}')
