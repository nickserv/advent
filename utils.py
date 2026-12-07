from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path


def parse_lines[T](func: Callable[[str], T], string: str) -> list[T]:
    """Parse each line of string with func and return a list of the results"""
    return list(map(func, string.splitlines()))


def read_input(day: int) -> str:
    """Read an input from a file"""
    return Path(f"resources/{day}.txt").read_text()


@dataclass(frozen=True, slots=True)
class Point:
    """A point in 2D space"""

    x: int
    y: int

    @staticmethod
    def parse(string: str) -> Point:
        """Parses a string of "x,y" into a Point"""
        x, _, y = string.partition(",")
        return Point(int(x), int(y))

    def __add__(self, other: Point) -> Point:
        return Point(self.x + other.x, self.y + other.y)

    def __floordiv__(self, other: int) -> Point:
        return Point(self.x // other, self.y // other)

    def __mod__(self, other: int) -> Point:
        return Point(self.x % other, self.y % other)

    def __divmod__(self, other: int) -> tuple[Point, Point]:
        return self // other, self % other

    def __str__(self) -> str:
        return f"{self.x},{self.y}"
