from aoc import *
from helpers import *

pipe_dirs = {
    "|": (V(-1, 0), V(1, 0)),
    "-": (V(0, -1), V(0, 1)),
    "F": (V(1, 0), V(0, 1)),
    "7": (V(1, 0), V(0, -1)),
    "L": (V(-1, 0), V(0, 1)),
    "J": (V(-1, 0), V(0, -1)),
}
all_dirs = {V(-1, 0), V(0, -1), V(0, 1), V(1, 0)}
pipe_cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


class Grid:
    def __init__(self, grid: dict[V, str], n: int, m: int) -> None:
        self.grid = grid
        self.n = n
        self.m = m
        self.pipes_total = count(p for p in grid.values() if p != "#")

    def can_place(self, pos: V, pipe: str) -> bool:
        grid = self.grid
        # all pipe directions are connected to other pipes or .
        for dir in pipe_dirs[pipe]:
            if pos + dir not in grid or grid[pos + dir] == "#":
                return False
            if grid[pos + dir] != "." and -dir not in pipe_dirs[grid[pos + dir]]:
                return False
        # all adjacent pipes are not blocked as well
        for dir in all_dirs - set(pipe_dirs[pipe]):
            if pos + dir not in grid or grid[pos + dir] == "#":
                continue
            if grid[pos + dir] != "." and -dir in pipe_dirs[grid[pos + dir]]:
                return False
        return True

    def can_place_complex(self, pos: V, pipe: str) -> bool:
        can = False
        grid = self.grid
        grid[pos] = pipe

        # placing a pipe doesn't close short loop
        for dir in pipe_dirs[pipe]:
            if grid[pos + dir] == "." and len(self.placeable(pos + dir)) == 1:
                grid[pos + dir] = self.placeable(pos + dir)[0]
                is_loop, loop_len = self.loop(pos)
                if is_loop and loop_len < self.pipes_total:
                    can = True
                grid[pos + dir] = "."

        # placing a pipe doesn't leave disconneted dots set
        for dir in all_dirs:
            if pos + dir in grid and grid[pos + dir] == "." and self.disconnected_dots(pos + dir):
                can = True

        grid[pos] = "."
        return can

    def placeable(self, pos: V, with_complex_checks: bool = False) -> list[str]:
        return [
            pipe
            for pipe in pipe_dirs.keys()
            if self.can_place(pos, pipe)
            and (not with_complex_checks or not self.can_place_complex(pos, pipe))
        ]

    def dots(self) -> list[V]:
        return [k for k, v in self.grid.items() if v == "."]

    def __setitem__(self, key: V, value: str) -> None:
        self.grid[key] = value

    def print_grid(self) -> None:
        for x in range(self.n):
            print("".join(self.grid[V(x, y)] for y in range(self.m)))
        print("-----------")

    def hash(self) -> int:
        return sum(
            pipe_cost[self.grid[V(x, y)]] * (1 + x + y * 1000)
            for x, y in range_2d(self.n, self.m)
            if self.grid[V(x, y)] in pipe_cost
        )

    def loop(self, pos: V) -> tuple[bool, int]:
        used = set()
        grid = self.grid
        cur, prev = pos, None
        while cur is not None and cur not in used and grid[cur] != ".":
            used.add(cur)
            cur, prev = (
                next((cur + dir for dir in pipe_dirs[grid[cur]] if prev is None or cur + dir != prev), None),
                cur,
            )
        return cur == pos, len(used)

    def disconnected_dots(self, pos: V) -> bool:
        dots = set()

        def dfs_dots(pos: V):
            if pos in dots or pos not in self.grid or self.grid[pos] != ".":
                return
            dots.add(pos)
            for dir in all_dirs:
                dfs_dots(pos + dir)

        dfs_dots(pos)
        return all(not self.placeable(dot) for dot in dots)


def place_loop(grid: Grid, with_complex_checks: bool) -> None:
    placed = True
    while placed:
        placed = False
        for dot in grid.dots():
            options = grid.placeable(dot, with_complex_checks=with_complex_checks)
            if len(options) == 1:
                grid[dot] = options[0]
                placed = True


def solve(r: Reader):
    g, n, m = r.read_grid_dict_v()
    grid = Grid(g, n, m)

    for with_complex_checks in [False, True]:
        place_loop(grid, with_complex_checks)
        print(grid.hash())


run(solve, skip_sample=True)
