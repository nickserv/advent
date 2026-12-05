from collections.abc import Callable
from pathlib import Path


def parse_lines[T](func: Callable[[str], T], string: str) -> list[T]:
    """Parse each line of string with func and return a list of the results"""
    return list(map(func, string.splitlines()))


def read_input(day: int) -> str:
    """Read an input from a file"""
    return Path(f"resources/{day}.txt").read_text("utf8")
