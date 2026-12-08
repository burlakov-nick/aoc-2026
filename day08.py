from aoc import *


def find(seed: str, pos: int) -> str:
    total, n = len(seed), 0
    while pos >= total:
        n, total = n + 1, total + n + 1
    while pos >= len(seed):
        # .. [n - 1 .. (n - 1) * 2] .. [total - n .. total - 1]
        if pos >= total - n:
            i = pos - (total - n)
            pos = (n - 1) * 2 - i
        n, total = n - 1, total - n
    return seed[pos]


def calc(seed: str, password_start: int, password_len: int) -> str:
    return "".join(find(seed, i - 1) for i in range(password_start, password_start + password_len))


def solve(r: Reader):
    [seed], [password_start], [password_len] = r.read(remove=["Seed:", "Password start:", "Password length:"])
    print(calc(seed, password_start, password_len))
    print(calc(seed, password_start + 100000000000000, password_len))


run(solve)
