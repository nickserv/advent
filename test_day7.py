from day7 import AbsoluteRule, MidpointRule, RelativeRule, parse_rules
from utils import Point

RULES = parse_rules("""A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""")


def test_parse_rules():
    assert RULES == {
        "A": AbsoluteRule(10606, 13707),
        "B": RelativeRule("A", 17, -161),
        "C": RelativeRule("D", -91, 60),
        "E": AbsoluteRule(10379, 13888),
        "G": RelativeRule("H", 0, 0),
        "SHOVEL": MidpointRule("F", "C"),
        "F": AbsoluteRule(9960, 13817),
        "D": MidpointRule("E", "B"),
    }


def test_resolve():
    assert RULES["SHOVEL"].resolve(RULES) == Point(10185, 13797)
