from aoc import *


def solve(r: Reader):
    grid, n, m = r.read_grid_dict_v()
    cnt, cnt_2 = 0, 0
    trees = {p for p, v in grid.items() if v == "#"}
    for p1 in trees:
        for p2 in trees:
            if p1 == p2:
                continue
            p3 = p2 + (p2 - p1).clockwise()
            p4 = p3 + (p3 - p2).clockwise()
            if p3 in trees and p4 in trees:
                if (p2 - p1).x == 0 or (p2 - p1).y == 0:
                    cnt += 1
                cnt_2 += 1
    print(cnt // 4)
    print(cnt_2 // 4)


run(solve)
