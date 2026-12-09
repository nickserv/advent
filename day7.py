from dataclasses import dataclass

from utils import Point, parse_lines, read_input


@dataclass(frozen=True, slots=True)
class AbsoluteRule:
    target: str
    point: Point


@dataclass(frozen=True, slots=True)
class RelativeRule:
    target: str
    other: str
    offset: Point


@dataclass(frozen=True, slots=True)
class MidpointRule:
    target: str
    first: str
    second: str


type LocationRule = AbsoluteRule | RelativeRule | MidpointRule
type Rules = list[LocationRule]


def resolve(rules: Rules, location: str) -> Point | None:
    for rule in filter(lambda rule: rule.target == location, rules):
        match rule:
            case AbsoluteRule(_, p):
                return p
            case RelativeRule(_, other, offset) if p := resolve(rules, other):
                return p + offset
            case MidpointRule(_, first, second):
                if (p1 := resolve(rules, first)) and (p2 := resolve(rules, second)):
                    midpoint, remainder = divmod(p1 + p2, 2)
                    assert remainder == Point(0, 0)
                    return midpoint


def parse_rule(string: str) -> LocationRule:
    tokens = string.split()
    assert tokens[1] == "is"
    match tokens[2]:
        case "at":
            return AbsoluteRule(tokens[0], Point.parse(tokens[3]))
        case "between":
            assert tokens[4] == "and"
            return MidpointRule(tokens[0], tokens[3], tokens[5])
        case _:
            assert tokens[3] == "from"
            return RelativeRule(tokens[0], tokens[4], Point.parse(tokens[2]))


if __name__ == "__main__":
    rules = parse_lines(parse_rule, read_input(7))
    print(resolve(rules, "SHOVEL"))
    print(resolve(rules, "X"))  # TODO: Fix backwards lookup
