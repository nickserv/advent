from dataclasses import dataclass
from typing import Protocol

from utils import Point, parse_lines, read_input


class LocationRule(Protocol):
    def resolve(self, rules: dict[str, LocationRule]) -> Point: ...


@dataclass(frozen=True, slots=True)
class AbsoluteRule(LocationRule):
    x: int
    y: int

    def resolve(self, rules: dict[str, LocationRule]) -> Point:
        return Point(self.x, self.y)


@dataclass(frozen=True, slots=True)
class RelativeRule(LocationRule):
    other: str
    x: int
    y: int

    def resolve(self, rules: dict[str, LocationRule]) -> Point:
        other = rules[self.other].resolve(rules)
        return Point(other.x + self.x, other.y + self.y)


@dataclass(frozen=True, slots=True)
class MidpointRule(LocationRule):
    first: str
    second: str

    def resolve(self, rules: dict[str, LocationRule]) -> Point:
        first = rules[self.first].resolve(rules)
        second = rules[self.second].resolve(rules)
        return Point((first.x + second.x) // 2, (first.y + second.y) // 2)


def parse_rule(string: str) -> tuple[str, LocationRule]:
    tokens = string.split()
    assert tokens[1] == "is"
    match tokens[2]:
        case "at":
            x, y = tokens[3].split(",")
            return tokens[0], AbsoluteRule(int(x), int(y))
        case "between":
            assert tokens[4] == "and"
            return tokens[0], MidpointRule(tokens[3], tokens[5])
        case _:
            assert tokens[3] == "from"
            x, y = tokens[2].split(",")
            return tokens[0], RelativeRule(tokens[4], int(x), int(y))


def parse_rules(string: str) -> dict[str, LocationRule]:
    return dict(parse_lines(parse_rule, string))


if __name__ == "__main__":
    rules = parse_rules(read_input(7))
    print(rules["SHOVEL"].resolve(rules))
    print(rules["X"].resolve(rules))  # TODO: Fix backwards lookup
