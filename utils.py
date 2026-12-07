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

    def __str__(self) -> str:
        return f"{self.x},{self.y}"
