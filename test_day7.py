from day7 import AbsoluteRule, MidpointRule, RelativeRule, parse_rules, resolve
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
        "A": AbsoluteRule(Point(10606, 13707)),
        "B": RelativeRule("A", Point(17, -161)),
        "C": RelativeRule("D", Point(-91, 60)),
        "E": AbsoluteRule(Point(10379, 13888)),
        "G": RelativeRule("H", Point(0, 0)),
        "SHOVEL": MidpointRule("F", "C"),
        "F": AbsoluteRule(Point(9960, 13817)),
        "D": MidpointRule("E", "B"),
    }


def test_resolve():
    assert resolve(RULES, "SHOVEL") == Point(10185, 13797)
