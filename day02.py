from aoc import *
from helpers import *


def walk_one(ws: str, i: int, p: str) -> int:
    walked = 1
    while ws[(i + walked) % len(ws)] != p:
        walked += 1
    return walked


def walk(ws: str, ps: str) -> int:
    total = 0
    for p in ps:
        total += walk_one(ws, total % len(ws), p)
    return total


def walk_2(ws: str, ps: str) -> int:
    total = 0
    f = frequencies(ps)
    while sum(f.values()):
        walked, best_color = max((walk_one(ws, total % len(ws), p), p) for p in f.keys())
        f[best_color] -= 1
        if f[best_color] == 0:
            del f[best_color]
        total += walked
    return total


def solve(r: Reader):
    waypoints = "roygbv"
    program = r.read_lines()[0]
    print(walk(waypoints, program))
    print(walk_2(waypoints, program))


run(solve)
