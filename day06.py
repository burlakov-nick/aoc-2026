# type: ignore
from typing import Iterator

from aoc import *
from helpers import *


class Graph:
    def __init__(self):
        self.g = defaultdict(set)

    def add(self, x: int, y: int):
        self.g[x].add(y)
        self.g[y].add(x)

    def count_neighbors(self, x: int) -> int:
        return len(self.g[x])

    def find_corner(self) -> tuple[int, tuple[int, int]]:
        for x in self.g:
            if self.count_neighbors(x) == 2:
                return x, tuple(self.g[x])
        assert False

    def is_border(self, x: int) -> bool:
        return self.count_neighbors(x) in (2, 3)

    def get_neighbor(self, x: int, predicate: Callable) -> int:
        return next(y for y in self.g[x] if predicate(y))

    def common_neighbors(self, x: int, y: int) -> set[int]:
        return self.g[x] & self.g[y]


class Grid:
    def __init__(self):
        self.by_id: dict[int, V] = dict()
        self.by_v: dict[V, int] = dict()

    def put(self, x: int, v: V):
        self.by_id[x] = v
        self.by_v[v] = x

    def __getitem__(self, item):
        if isinstance(item, int):
            return self.by_id[item]
        elif isinstance(item, V):
            return self.by_v[item]
        else:
            assert False

    def __setitem__(self, k, v):
        if isinstance(k, int) and isinstance(v, V):
            self.put(k, v)
        elif isinstance(k, V) and isinstance(v, int):
            self.put(v, k)
        else:
            assert False

    def __contains__(self, key: int | V) -> bool:
        return key in (self.by_v if isinstance(key, V) else self.by_id)

    def get_box(self) -> tuple[int, int, int, int]:
        lx = min(v.x for v in self.by_v.keys())
        rx = max(v.x for v in self.by_v.keys())
        ly = min(v.y for v in self.by_v.keys())
        ry = max(v.y for v in self.by_v.keys())
        return lx, rx, ly, ry

    def __repr__(self) -> str:
        lx, rx, ly, ry = self.get_box()
        return "\n".join(
            "\t".join(str(self.by_v[V(x, y)]) if V(x, y) in self.by_v else "-" for y in range(ly, ry + 1))
            for x in range(lx, rx + 1)
        )

    def move(self, v: V) -> Grid:
        return self._apply(lambda p: p + v)

    def flip(self) -> Grid:
        return self._apply(lambda p: V(-p.x, p.y))

    def rotate(self) -> Grid:
        return self._apply(lambda p: V(-p.y, p.x))

    def _apply(self, f: Callable[[V], V]) -> Grid:
        result = Grid()
        for i, v in self.by_id.items():
            result[i] = f(v)
        return result

    def orientations(self) -> Iterator[Grid]:
        grid = self
        for _ in range(2):
            for _ in range(4):
                yield grid
                grid = grid.rotate()
            grid = grid.flip()


def solve(r: Reader):
    lines = r.read(remove=["-", ","])
    graph = Graph()
    for line in lines:
        x, *rest = line
        for y in rest:
            graph.add(x, y)

    start, (right, bottom) = graph.find_corner()

    grid = Grid()
    grid[start] = V(0, 0)

    prev = start
    while graph.count_neighbors(right) == 3:
        grid[right] = grid[prev] + V(0, 1)
        prev, right = right, graph.get_neighbor(right, lambda i: i != prev and graph.is_border(i))
    grid[right] = grid[prev] + V(0, 1)

    prev = start
    while graph.count_neighbors(bottom) == 3:
        grid[bottom] = grid[prev] + V(1, 0)
        prev, bottom = bottom, graph.get_neighbor(bottom, lambda i: i != prev and graph.is_border(i))
    grid[bottom] = grid[prev] + V(1, 0)

    lx, rx, ly, ry = grid.get_box()
    for x in range(lx + 1, rx + 1):
        for y in range(ly + 1, ry + 1):
            top, left = grid[V(x - 1, y)], grid[V(x, y - 1)]
            center = next(i for i in graph.common_neighbors(top, left) if i not in grid)
            grid[V(x, y)] = center

    print(grid[V(rx // 2, ry // 2)])

    targets = {1: V(47, 30), 2: V(29, 59), 3: V(56, 35)}
    for grid in grid.orientations():
        shift = targets[1] - grid[1]
        if all(grid[i] + shift == t for i, t in targets.items()):
            print(grid[2026] + shift)
            return


run(solve, skip_sample=True)
