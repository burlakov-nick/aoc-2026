from aoc import *
from helpers import *


def solve(r: Reader):
    f = frequencies(r.read(int))
    for reverse in (True, False):
        x, y, z, *_ = sorted(f, key=f.get, reverse=reverse) # type: ignore
        print(x * y * z)


run(solve)
