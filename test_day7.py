import pytest

import day7 as day
from utils import Point, parse_lines

RULES: day.Rules = [
    day.AbsoluteRule("X", Point(123, 456)),
    day.RelativeRule("Y", "X", Point(-2, 8)),
    day.MidpointRule("Z", "X", "Y"),
]
RULE_STRINGS = [
    "X is at 123,456",
    "Y is -2,+8 from X",
    "Z is between X and Y",
]
RULE_IDS = [type(rule).__name__ for rule in RULES]


@pytest.mark.parametrize(
    ("string", "expected"),
    list(zip(RULE_STRINGS, RULES, strict=True)),
    ids=RULE_IDS,
)
def test_parse_rule(string: str, expected: day.LocationRule):
    assert day.parse_rule(string) == expected


@pytest.mark.parametrize(
    ("location", "expected"),
    [
        ("X", Point(123, 456)),
        ("Y", Point(121, 464)),
        ("Z", Point(122, 460)),
    ],
    ids=RULE_IDS,
)
def test_resolve(location: str, expected: Point):
    assert day.resolve(RULES, location) == expected


EXAMPLE_INPUT = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

EXAMPLE_EXPECTED = {
    "F": Point(9960, 13817),
    "B": Point(10623, 13546),
    "D": Point(10501, 13717),
    "C": Point(10410, 13777),
    "SHOVEL": Point(10185, 13797),
}


@pytest.fixture(scope="module")
def example() -> day.Rules:
    return parse_lines(day.parse_rule, EXAMPLE_INPUT)


@pytest.mark.parametrize("location", EXAMPLE_EXPECTED)
def test_example(location: str, example: day.Rules):
    """Integration test with complete example from part 1"""
    assert day.resolve(example, location) == EXAMPLE_EXPECTED[location]
