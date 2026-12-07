import networkx as nx

from utils import parse_lines, read_input


def middle(lights: nx.Graph[int]) -> int:
    return nx.center(lights)[0]


def parse_adjacency(string: str) -> tuple[int, list[int]]:
    origin, _, rest = string.partition("-")
    return int(origin), list(map(int, rest.split(",")))


def parse_lights(string: str) -> nx.Graph[int]:
    return nx.Graph(dict(parse_lines(parse_adjacency, string)))


if __name__ == "__main__":
    lights = parse_lights(read_input(6))
    print(middle(lights))
