# type: ignore
from sympy import Expr, Symbol, linsolve

from aoc import *


def solve(r: Reader):
    xs, ys = list[Expr](), list[Expr]()
    for line in r.read(remove=","):
        match line:
            case (v, _, "at", x, y):
                xs.append(Symbol(v) - int(x))
                ys.append(Symbol(v) - int(y))
            case (v, _, x, y, "from", f):
                xs.append(Symbol(v) - Symbol(f) - int(x))
                ys.append(Symbol(v) - Symbol(f) - int(y))
            case (v, _, "between", left, _, right):
                mid = 2 * Symbol(v) - Symbol(left) - Symbol(right)
                xs.append(mid)
                ys.append(mid)
            case _:
                raise ValueError(line)

    for target in ("SHOVEL", "X"):
        print(target, _locate(xs, target), _locate(ys, target))


def _locate(eqs: list[Expr], target: str) -> int:
    symbols = list({s for eq in eqs for s in eq.free_symbols})
    (solution,) = linsolve(eqs, symbols)
    value = solution[symbols.index(Symbol(target))]
    if value.free_symbols:
        raise ValueError(f"{target} is not fixed: {value}")
    return int(value)


run(solve, skip_sample=True)
