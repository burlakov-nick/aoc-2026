from pprint import pprint
from shutil import move

from aoc import *
from helpers import *


def parse(lines: list[str]) -> list[tuple[str, list[str], list[str]]]:
    rooms = []
    i = 0
    while i < len(lines):
        id = clean(lines[i], remove=["Room", '"', ":"]).strip()
        i += 2
        recursive, mundane = [], []
        while lines[i] != "":
            recursive.append(lines[i])
            i += 1
        i += 1
        while i < len(lines) and lines[i] != "":
            mundane.append(lines[i])
            i += 1
        rooms.append((id, recursive, mundane))
        i += 2
    return rooms


def get_side(x: int, y: int, n: int, m: int) -> int | None:
    if x == 0:
        return 0
    if y == m - 1:
        return 1
    if x == n - 1:
        return 2
    if y == 0:
        return 3
    return None


DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def search_sides_mundane(grid: list[str], x: int, y: int, n: int, m: int) -> list[tuple[int, int]]:
    seen = set()
    sides = []

    def rec(x: int, y: int, dist: int):
        if grid[x][y] == "#":
            return
        if (side := get_side(x, y, n, m)) is not None:
            sides.append((side, dist + 1))
        seen.add((x, y))
        for ns in range(4):
            dx, dy = DIRECTIONS[ns]
            nx, ny, ndist = x + dx, y + dy, dist + 1
            if (nx, ny) not in seen and 0 <= nx < n and 0 <= ny < m:
                rec(nx, ny, ndist)

    rec(x, y, 0)
    return sides


def search_sides_recursive(
    grid: list[str], moves: dict[tuple, int], iter: int, x: int, y: int, n: int, m: int
) -> list[tuple[int, int]]:
    seen = set()
    sides = []

    def rec(x: int, y: int, s: int, dist: int):
        seen.add((x, y, s))
        for ns in range(4):
            ndist = moves.get((iter, grid[x][y], s, ns), None)
            if ndist is None:
                continue
            ndist += dist
            dx, dy = DIRECTIONS[ns]
            nx, ny = x + dx, y + dy
            if ndist is not None and (nx, ny, ns ^ 2) not in seen:
                if nx < 0 or nx >= n or ny < 0 or ny >= m:
                    sides.append((ns, ndist))
                else:
                    rec(nx, ny, ns ^ 2, ndist)

    rec(x, y, get_side(x, y, n, m), 0)  # pyright: ignore[reportArgumentType]
    return sides


def solve(r: Reader):
    rooms = parse(r.read_lines())
    n, m = len(rooms[0][1]), len(rooms[0][1][0])
    moves: dict[tuple, int] = dict()

    for room in rooms:
        id, _, mundane = room
        for x, y in range_2d(n, m):
            if (side := get_side(x, y, n, m)) is not None:
                other_sides = search_sides_mundane(mundane, x, y, n, m)
                for other, dist in other_sides:
                    if side == other:
                        continue
                    moves[(0, id, side, other)] = dist

    niter = 10
    for iter in range(1, niter):
        for room in rooms:
            id, recursive, _ = room
            for x, y in range_2d(n, m):
                if (side := get_side(x, y, n, m)) is not None:
                    for other, dist in search_sides_recursive(recursive, moves, iter - 1, x, y, n, m):
                        if side == other:
                            continue
                        moves[(iter, id, side, other)] = dist

    print(moves[(niter - 1, "T", 3, 1)] - 1)


run(solve)
