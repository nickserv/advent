from collections import Counter
from collections.abc import Iterable
from functools import reduce
from operator import itemgetter, mul

from utils import parse_lines, read_input


def _common_product(ns: Iterable[tuple[int, int]]) -> int:
    return reduce(mul, map(itemgetter(0), ns))


def most_common(ids: Counter[int]) -> int:
    return _common_product(ids.most_common(3))


def least_common(ids: Counter[int]) -> int:
    return _common_product(ids.most_common()[-3:])


def parse_ids(string: str) -> Counter[int]:
    return Counter(parse_lines(int, string))


if __name__ == "__main__":
    ids_ = parse_ids(read_input(1))
    print(most_common(ids_))
    print(least_common(ids_))
