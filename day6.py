import re

import networkx as nx

from utils import read_input


def middle(lights: nx.Graph[int]) -> int:
    return nx.center(lights)[0]


def parse_lights(string: str) -> nx.Graph[int]:
    graph: nx.Graph[int] = nx.Graph()
    for line in string.splitlines():
        light, *neighbors = map(int, re.split(r"[\-,]", line))
        for neighbor in neighbors:
            graph.add_edge(light, neighbor)
    return graph


if __name__ == "__main__":
    lights = parse_lights(read_input(6))
    print(middle(lights))
