from day7 import ExactPoint, HalfwayPoint, RelativePoint, parse_points
from utils import Point

POINTS = parse_points("""A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""")


def test_parse_points():
    assert POINTS == {
        "A": ExactPoint(10606, 13707),
        "B": RelativePoint("A", 17, -161),
        "C": RelativePoint("D", -91, 60),
        "E": ExactPoint(10379, 13888),
        "G": RelativePoint("H", 0, 0),
        "SHOVEL": HalfwayPoint("F", "C"),
        "F": ExactPoint(9960, 13817),
        "D": HalfwayPoint("E", "B"),
    }


def test_resolve():
    assert POINTS["SHOVEL"].resolve(POINTS) == Point(10185, 13797)
