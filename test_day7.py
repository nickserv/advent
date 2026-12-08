import pytest

import day7 as day
from utils import Point

RULES = {
    "X": day.AbsoluteRule(Point(123, 456)),
    "Y": day.RelativeRule("X", Point(-2, 8)),
    "Z": day.MidpointRule("X", "Y"),
}
RULE_IDS = ["AbsoluteRule", "RelativeRule", "MidpointRule"]


@pytest.mark.parametrize(
    "string",
    [
        "X is at 123,456",
        "Y is -2,+8 from X",
        "Z is between X and Y",
    ],
    ids=RULE_IDS,
)
def test_parse_rule(string: str):
    name = string.split(maxsplit=1)[0]
    assert day.parse_rule(string) == (name, RULES[name])


@pytest.mark.parametrize(
    ("name", "resolved"),
    [
        ("X", Point(123, 456)),
        ("Y", Point(121, 464)),
        ("Z", Point(122, 460)),
    ],
    ids=RULE_IDS,
)
def test_resolve(name: str, resolved: Point):
    assert day.resolve(RULES, name) == resolved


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
    return day.parse_rules(EXAMPLE_INPUT)


@pytest.mark.parametrize("name", EXAMPLE_EXPECTED)
def test_example(name: str, example: day.Rules):
    """Integration test with complete example from part 1"""
    assert day.resolve(example, name) == EXAMPLE_EXPECTED[name]
