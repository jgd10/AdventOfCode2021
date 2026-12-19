from dataclasses import dataclass

from aoc import InputType, parse_file, timer


@dataclass
class Signal:
    input: list[str]
    output: list[str]
    char_map: dict[frozenset[str], int] = None
    
    def read(self):
        input_translated = []
        output_translated = []
        
        for item in self.input:
            input_translated.append(self.string_to_number(item))
        for item in self.output:
            output_translated.append(f'{self.string_to_number(item)}')
        return ''.join(output_translated)

    @classmethod
    def from_string(cls, string: str):
        input_, output = string.split('|')
        inputs = [s.strip() for s in input_.split()]
        outputs = [s.strip() for s in output.split()]
        return cls(inputs, outputs)
    
    def string_to_number(self, string: str) -> int:
        if self.char_map is None:
            self.translate()
        s = frozenset([c for c in string])
        return self.char_map[s]

    def translate(self):
        segment_map = {'a': '', 'b': '', 'c': '', 'd': '', 'e': '', 'f': '',
                       'g': ''}
        digit_map = {i + 1: set() for i in range(8)}
        all_digits = set(
            item for item in self.output + self.input if len(item) != 5)
        f_digit = set.intersection(*[{c for c in item} for item in all_digits])
        assert len(f_digit) == 1
        segment_map['f'] = f_digit.pop()
        len_map = {}
        for item in self.output + self.input:
            if len(item) not in len_map:
                len_map[len(item)] = set()
            len_map[len(item)].add(item)
            
        ones = {c for item in len_map[2] for c in item}  # 1
        eights = {item for item in len_map[7]}.pop()
        fours = {c for item in len_map[4] for c in item}


        item3, item2 = ones
        if item3 == segment_map['f']:
            segment_map['c'] = item2
        elif item2 == segment_map['f']:
            segment_map['c'] = item3
        sevens = {c for item in len_map[3] for c in item}
        if segment_map['c'] and segment_map['f']:
            c1, c2, c3 = sevens
            if {c1, c2} == {segment_map['c'], segment_map['f']}:
                segment_map['a'] = c3
            elif {c1, c3} == {segment_map['c'], segment_map['f']}:
                segment_map['a'] = c2
            elif {c2, c3} == {segment_map['c'], segment_map['f']}:
                segment_map['a'] = c1

        
        twos = {item for item in len_map[5] if segment_map['f'] not in 
                item}.pop()
        dc = fours.intersection(twos)
        segment_map['d'] = {c for c in dc if c != segment_map['c']}.pop()
        
        b = {c for c in fours if
             c not in {segment_map['c'], segment_map['f'], segment_map['d']}}
        segment_map['b'] = b.pop()

        threes = {item for item in len_map[5] if segment_map['f'] in 
                  item and segment_map['c'] in item}.pop()
        segment_map['e'] = (set(twos) - set(threes)).pop()
        
        g_set = {c for c in eights} - {v for v in segment_map.values() if v}
        segment_map['g'] = g_set.pop()
        base_map = {'abcefg': 0, 'cf': 1, 'acdeg': 2, 'acdfg': 3, 'bcdf': 4,
                    'abdfg': 5, 'abdefg': 6, 'acf': 7, 'abcdefg': 8, 
                    'abcdfg': 9}
        base_map = {frozenset([c for c in key]): v for key, v in base_map.items()}
        char_map = {}
        for k, v in base_map.items():
            new = frozenset([segment_map[c] for c in k])
            char_map[new] = v
        self.char_map = char_map

    def count_output_digits(self):
        counts = {i + 1: 0 for i in range(8)}

        for op in self.output:
            if len(op) == 2:  # 1
                counts[1] += 1
            elif len(op) == 3:
                counts[7] += 1
            elif len(op) == 4:
                counts[4] += 1
            elif len(op) == 7:
                counts[8] += 1
        return counts


@timer()
def part1(input_: InputType) -> int:
    data = parse_file(input_)
    signals = []
    total = 0
    for row in data:
        s = Signal.from_string(row)
        counts = s.count_output_digits()
        total += sum(counts.values())
    return total


@timer()
def part2(input_: InputType) -> int:
    data = parse_file(input_)
    total = 0
    for row in data:
        s = Signal.from_string(row)
        value = int(s.read())
        total += value

    return total


if __name__ == "__main__":
    print(f'Part 1: {part1(InputType.INPUT)}')
    print(f'Part 2: {part2(InputType.INPUT)}')
