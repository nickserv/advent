from collections import Counter

import day1 as day

COUNTER = Counter([
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
])


def test_most_common():
    assert day.most_common(COUNTER) == 186276


def test_least_common():
    assert day.least_common(COUNTER) == 193050
