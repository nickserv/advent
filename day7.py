from dataclasses import dataclass

from utils import Point, parse_lines, read_input


@dataclass(frozen=True, slots=True)
class AbsoluteRule:
    point: Point


@dataclass(frozen=True, slots=True)
class RelativeRule:
    other: str
    offset: Point


@dataclass(frozen=True, slots=True)
class MidpointRule:
    first: str
    second: str


type LocationRule = AbsoluteRule | RelativeRule | MidpointRule


def resolve(rules: dict[str, LocationRule], location: str) -> Point:
    match rules[location]:
        case AbsoluteRule(point):
            return point
        case RelativeRule(other, offset):
            return resolve(rules, other) + offset
        case MidpointRule(first, second):
            total = resolve(rules, first) + resolve(rules, second)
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
    print(resolve(rules, "SHOVEL"))
    print(resolve(rules, "X"))  # TODO: Fix backwards lookup
