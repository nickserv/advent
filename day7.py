from dataclasses import dataclass
from typing import Protocol

from utils import Point, parse_lines, read_input


class ResolvablePoint(Protocol):
    def resolve(self, points: dict[str, ResolvablePoint]) -> Point: ...


@dataclass(frozen=True, slots=True)
class ExactPoint(ResolvablePoint):
    x: int
    y: int

    def resolve(self, points: dict[str, ResolvablePoint]) -> Point:
        return Point(self.x, self.y)


@dataclass(frozen=True, slots=True)
class RelativePoint(ResolvablePoint):
    other: str
    x: int
    y: int

    def resolve(self, points: dict[str, ResolvablePoint]) -> Point:
        other_resolved = points[self.other].resolve(points)
        return Point(other_resolved.x + self.x, other_resolved.y + self.y)


@dataclass(frozen=True, slots=True)
class HalfwayPoint(ResolvablePoint):
    first: str
    second: str

    def resolve(self, points: dict[str, ResolvablePoint]) -> Point:
        first_resolved = points[self.first].resolve(points)
        second_resolved = points[self.second].resolve(points)
        return Point(
            (first_resolved.x + second_resolved.x) // 2,
            (first_resolved.y + second_resolved.y) // 2,
        )


def parse_point(string: str) -> tuple[str, ResolvablePoint]:
    tokens = string.split()
    assert tokens[1] == "is"
    match tokens[2]:
        case "at":
            x, y = tokens[3].split(",")
            return tokens[0], ExactPoint(int(x), int(y))
        case "between":
            assert tokens[4] == "and"
            return tokens[0], HalfwayPoint(tokens[3], tokens[5])
        case _:
            assert tokens[3] == "from"
            x, y = tokens[2].split(",")
            return tokens[0], RelativePoint(tokens[4], int(x), int(y))


def parse_points(string: str) -> dict[str, ResolvablePoint]:
    return dict(parse_lines(parse_point, string))


if __name__ == "__main__":
    points = parse_points(read_input(7))
    print(points["SHOVEL"].resolve(points))
    print(points["X"].resolve(points))  # TODO: Fix backwards lookup
