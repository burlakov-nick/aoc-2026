from collections.abc import Iterator

from aoc import *


def apply(ops: list[str], x: int) -> Iterator[int]:
    for op in ops:
        if (value := try_parse_int(op)) is not None:
            yield x * 10 + value
        elif op.startswith("*"):
            yield x * int(op[1:])
        elif op.startswith("/"):
            yield x // int(op[1:])
        elif op.find("->") > 0:
            source, target = op.split("->")
            yield int(str(x).replace(source, target))
        elif op == "oct":
            yield int(oct(x)[2:])
        elif op == "bksp":
            nx = str(x)[: len(str(x)) - 1]
            yield int(nx or "0")


def solve_1(ops: list[str]) -> int:
    seen: set[int] = set()

    def rec(x: int, turn: int) -> None:
        if turn == 3:
            seen.add(x)
            return
        for nx in apply(ops, x):
            rec(nx, turn + 1)

    rec(0, 0)
    return sum(seen)


def solve_2(ops: list[str]) -> int:
    seen: set[int] = set()

    def rec(x: int) -> None:
        if len(str(x)) > 4 or x in seen:
            return
        seen.add(x)
        for nx in apply(ops, x):
            rec(nx)

    rec(0)
    return sum(seen)


def solve(r: Reader):
    ops: list[str] = r.read(remove=["[", "]"])[0]
    print(solve_1(ops))
    print(solve_2(ops))


run(solve)
