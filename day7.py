from dataclasses import dataclass
from typing import Protocol

from utils import Point, parse_lines, read_input


class LocationRule(Protocol):
    def resolve(self, rules: dict[str, LocationRule]) -> Point: ...


@dataclass(frozen=True, slots=True)
class AbsoluteRule(LocationRule):
    point: Point

    def resolve(self, rules: dict[str, LocationRule]) -> Point:
        return self.point


@dataclass(frozen=True, slots=True)
class RelativeRule(LocationRule):
    other: str
    offset: Point

    def resolve(self, rules: dict[str, LocationRule]) -> Point:
        return rules[self.other].resolve(rules) + self.offset


@dataclass(frozen=True, slots=True)
class MidpointRule(LocationRule):
    first: str
    second: str

    def resolve(self, rules: dict[str, LocationRule]) -> Point:
        total = rules[self.first].resolve(rules) + rules[self.second].resolve(rules)
        midpoint, remainder = divmod(total, 2)
        assert remainder == Point(0, 0)
        return midpoint


def parse_rule(string: str) -> tuple[str, LocationRule]:
    tokens = string.split()
    assert tokens[1] == "is"
    match tokens[2]:
        case "at":
            return tokens[0], AbsoluteRule(Point.parse(tokens[3]))
        case "between":
            assert tokens[4] == "and"
            return tokens[0], MidpointRule(tokens[3], tokens[5])
        case _:
            assert tokens[3] == "from"
            return tokens[0], RelativeRule(tokens[4], Point.parse(tokens[2]))


def parse_rules(string: str) -> dict[str, LocationRule]:
    return dict(parse_lines(parse_rule, string))


if __name__ == "__main__":
    rules = parse_rules(read_input(7))
    print(rules["SHOVEL"].resolve(rules))
    print(rules["X"].resolve(rules))  # TODO: Fix backwards lookup
