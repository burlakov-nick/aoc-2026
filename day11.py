from aoc import *
from helpers import *

INF = 10**30


def eval(lines: list, acc: int) -> int:
    for line in lines:
        _, _, left, op, right, *rest = line
        if rest:
            _, _, cmp, bound = rest
            if cmp == "<" and acc >= bound:
                continue
            if cmp == ">" and acc <= bound:
                continue
        if op == "+":
            acc += right
        else:
            acc = left - acc
    return acc


class Range:
    def __init__(self, left: int, right: int) -> None:
        self.left = left
        self.right = right

    def __add__(self, value: int) -> Range:
        return Range(self.left + value, self.right + value)

    def __sub__(self, value: int) -> Range:
        return Range(self.left - value, self.right - value)

    def __neg__(self) -> Range:
        return Range(-self.right, -self.left)

    def length(self) -> int:
        return self.right - self.left + 1

    def __repr__(self) -> str:
        return f"({self.left}, {self.right})"


class RangeList:
    def __init__(self, items: list[Range]) -> None:
        self.items = items

    def __add__(self, value: int | RangeList) -> RangeList:
        if isinstance(value, int):
            return RangeList([i + value for i in self.items])
        assert isinstance(value, RangeList)

        items = sorted([*self.items, *value.items], key=lambda x: (x.left, x.right))
        normalized = []
        left, right = items[0].left, items[0].right
        for item in items[1:]:
            if item.left <= right + 1:
                right = max(right, item.right)
            else:
                normalized.append(Range(left, right))
                left, right = item.left, item.right
        normalized.append(Range(left, right))
        return RangeList(normalized)

    def __sub__(self, value: int) -> RangeList:
        return RangeList([i - value for i in self.items])

    def __neg__(self) -> RangeList:
        return RangeList([-i for i in reversed(self.items)])

    def length_sum(self) -> int:
        return sum(i.length() for i in self.items)

    def clip(self, left: int, right: int) -> RangeList:
        result = []
        for item in self.items:
            l, r = max(left, item.left), min(right, item.right)
            if l > r:
                continue
            result.append(Range(l, r))
        return RangeList(result)

    def __lt__(self, bound: int) -> RangeList:
        return self.clip(-INF, bound - 1)

    def __le__(self, bound: int) -> RangeList:
        return self.clip(-INF, bound)

    def __gt__(self, bound: int) -> RangeList:
        return self.clip(bound + 1, INF)

    def __ge__(self, bound: int) -> RangeList:
        return self.clip(bound, INF)

    def __repr__(self) -> str:
        return ",".join(str(i) for i in self.items)


def reverse_eval(lines: list) -> int:
    ranges = RangeList([Range(2026, 2026)])
    for line in reversed(lines):
        _, _, left, op, right, *rest = line

        def perform_op(rl: RangeList) -> RangeList:
            if op == "+":
                return ranges - right
            else:
                return (-ranges) + left

        if rest:
            _, _, cmp, bound = rest
            # after = op(before) if before < bound else before
            # after = (after >= bound) + op(after)(<bound)
            if cmp == "<":
                ranges = (ranges >= bound) + (perform_op(ranges) < bound)
            # after = op(before) if before > bound else before
            # after = (after <= bound) + op(after)(>bound)
            if cmp == ">":
                ranges = (ranges <= bound) + (perform_op(ranges) > bound)
        else:
            ranges = perform_op(ranges)

    return ranges.length_sum()


def solve(r: Reader):
    lines = r.read()
    print(eval(lines, 2026))
    print(reverse_eval(lines))


run(solve)
