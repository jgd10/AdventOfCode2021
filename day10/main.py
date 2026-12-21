from dataclasses import dataclass

from aoc import InputType, parse_file, timer


OPEN_CHARS = '({[<'
CLOSE_CHARS = ')}]>'
CHAR_MAP = {'(': ')',
            ')': '(',
            '{': '}',
            '}': '{',
            '[': ']',
            ']': '[',
            '<': '>',
            '>': '<'}

CHAR_COSTS = {')': 3,
              ']': 57,
              '}': 1197,
              '>': 25137}

CHAR_COSTS2 = {')': 1,
              ']': 2,
              '}': 3,
              '>': 4}


@dataclass
class Line:
    string: str
    _open_count: dict[str, int] = None
    _close_count: dict[str, int] = None

    @classmethod
    def from_string(cls, string: str):
        return Line(string)
    
    @property
    def open_count(self):
        if self._open_count is None:
            self.parse_line()
        return self._open_count

    @property
    def close_count(self):
        if self._close_count is None:
            self.parse_line()
        return self._close_count
    
    def parse_line(self):
        open_count = {c: 0 for c in OPEN_CHARS}
        close_count = {c: 0 for c in CLOSE_CHARS}
        print(self.string)
        for c in self.string:
            if c in OPEN_CHARS:
                open_count[c] += 1
            if c in CLOSE_CHARS:
                close_count[c] += 1
        self._open_count = open_count
        self._close_count = close_count
        
    def find_unexpected_char(self):
        open_stack = []
        for c in self.string:
            if c in OPEN_CHARS:
                open_stack.append(c)
            if c in CLOSE_CHARS:
                if CHAR_MAP[c] == open_stack[-1]:
                    open_stack.pop()
                else:
                    return c
        return None
    
    def find_completions(self):
        open_stack = []
        for c in self.string:
            if c in OPEN_CHARS:
                open_stack.append(c)
            if c in CLOSE_CHARS:
                if CHAR_MAP[c] == open_stack[-1]:
                    open_stack.pop()
        closers = [CHAR_MAP[c] for c in open_stack[::-1]]
        return ''.join(closers)

    @property
    def is_complete(self) -> bool:
        open_chars = sum(v for v in self.open_count.values())
        close_chars = sum(v for v in self.close_count.values())
        return open_chars == close_chars
    
    def missing_chars(self):
        missing_chars = {k: 0 for k in OPEN_CHARS+CLOSE_CHARS}
        for k in OPEN_CHARS:
            if self.open_count[k] > self.close_count[CHAR_MAP[k]]:
                missing_chars[CHAR_MAP[k]] = self.open_count[k] - self.close_count[CHAR_MAP[k]]
            if self.open_count[k] < self.close_count[CHAR_MAP[k]]:
                missing_chars[k] =  self.close_count[CHAR_MAP[k]] - self.open_count[k]
        return missing_chars
    
    def is_corrupted(self):
        return (self.is_complete 
                and sum(v for v in self.missing_chars().values()) > 0)
            


@timer()
def part1(input_: InputType) -> int:
    data = parse_file(input_)
    total = 0
    for row in data:
        line = Line(row)
        c = line.find_unexpected_char()
        if c is not None:
            total += CHAR_COSTS[c]
        #print(line.missing_chars())
    return total


@timer()
def part2(input_: InputType) -> int:
    data = parse_file(input_)
    scores = []
    for row in data:
        line = Line(row)
        c = line.find_unexpected_char()
        if c is None:
            result = line.find_completions()
            total = 0
            for k in result:
                total *= 5
                total += CHAR_COSTS2[k]
            scores.append(total)
    scores = sorted(scores)
    n = len(scores)
    return scores[n//2]
    
        

if __name__ == "__main__":
    print(f'Part 1: {part1(InputType.INPUT)}')
    print(f'Part 2: {part2(InputType.INPUT)}')
