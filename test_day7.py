import pytest

import day7 as day
from utils import Point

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


EXAMPLE_RULES: day.Rules = [
    day.AbsoluteRule("A", Point(10606, 13707)),
    day.RelativeRule("B", "A", Point(17, -161)),
    day.RelativeRule("C", "D", Point(-91, 60)),
    day.AbsoluteRule("E", Point(10379, 13888)),
    day.RelativeRule("G", "H", Point(0, 0)),
    day.MidpointRule("SHOVEL", "F", "C"),
    day.AbsoluteRule("F", Point(9960, 13817)),
    day.MidpointRule("D", "E", "B"),
]


@pytest.mark.parametrize(
    "location",
    EXAMPLE_EXPECTED := {
        "F": Point(9960, 13817),
        "B": Point(10623, 13546),
        "D": Point(10501, 13717),
        "C": Point(10410, 13777),
        "SHOVEL": Point(10185, 13797),
    },
)
def test_example(location: str):
    """Integration test with complete example from part 1"""
    assert day.resolve(EXAMPLE_RULES, location) == EXAMPLE_EXPECTED[location]
