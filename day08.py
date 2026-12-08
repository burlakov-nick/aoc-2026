from aoc import *


def find(seed: str, pos: int) -> str:
    if pos < len(seed):
        return seed[pos]
    total, n = len(seed), 0
    while pos >= total:
        n += 1
        total += n
    while pos >= len(seed):
        # .. [n - 1 .. n - 1 + n - 1] .. [suffix_start .. total - 1]
        suffix_start = total - n
        if pos < suffix_start:
            total -= n
            n -= 1
            continue
        i = pos - suffix_start
        pos = n * 2 - 2 - i
        total -= n
        n -= 1
    return seed[pos]


def solve(r: Reader):
    [seed], [password_start], [password_len] = r.read(remove=["Seed:", "Password start:", "Password length:"])

    print("".join(find(seed, i - 1) for i in range(password_start, password_start + password_len)))

    password_start += 100000000000000
    print("".join(find(seed, i - 1) for i in range(password_start, password_start + password_len)))


run(solve)
