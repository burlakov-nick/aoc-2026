from aoc import *


def match(line: str, size: int) -> bool:
    n_words = range((len(line) + size - 1) // size)
    for i in range(size):
        chars = {line[word * size + i] if word * size + i < len(line) else "?" for word in n_words}
        if len(chars - {"?"}) > 1:
            return False
    return True


def find_min(line: str) -> int:
    return next(i for i in range(1, len(line) + 1) if match(line, i))


def solve(r: Reader):
    lines = r.read_lines()
    print(sum(find_min(line) for line in lines))
    print(find_min("".join(lines)))


run(solve)
