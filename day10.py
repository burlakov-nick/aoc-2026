# type: ignore
from collections import deque

from aoc import *
from vec import DIRECTIONS_4


def dfs(grid: dict[V, str], pos: V, used: set[V]) -> int | None:
    if pos not in grid or grid[pos] == "#" or pos in used:
        return None
    if grid[pos] == "S":
        return 0
    used.add(pos)
    for new_pos in pos.neighbors_4():
        dist = dfs(grid, new_pos, used)
        if dist is not None:
            return dist + 1
    return None


def part_1(grids: list[dict[V, str]]) -> int:
    res = 1
    for grid in grids:
        res *= sum(dfs(grid, pos, set()) for pos, cell in grid.items() if cell == "@")
    return res


def try_move(grid: dict[V, str], pos_list: tuple[V], shift: V) -> tuple[V]:
    def move(v: V) -> V:
        if v + shift in grid and grid[v + shift] != "#":
            return v + shift
        return v

    return tuple(move(pos) for pos in pos_list)


def bfs(grid: dict[V, str], start: tuple[V, ...], finish: tuple[V, ...]) -> int:
    dist: dict[V, int] = dict()
    q = deque()
    q.append(start)
    dist[start] = 0
    while q:
        cur = q.popleft()
        if cur == finish:
            return dist[cur]
        for shift in DIRECTIONS_4:
            to = try_move(grid, cur, shift)
            if to not in dist:
                dist[to] = dist[cur] + 1
                q.append(to)
    assert False


def part_2(grids: list[dict[V, str]]) -> int:
    res = 1
    for grid in grids:
        start = tuple(pos for pos, cell in grid.items() if cell == "@")
        finish = tuple(pos for pos, cell in grid.items() if cell == "S")
        i = bfs(grid, start, finish)
        res *= i
    return res


def solve(r: Reader):
    blocks = r.read_blocks(parse=lambda s: s)
    grids = []
    for block in blocks:
        grids.append({V(x, y): block[x][y] for x, y, v in helpers.cells(block)})
    print(part_1(grids))
    print(part_2(grids))


run(solve)
