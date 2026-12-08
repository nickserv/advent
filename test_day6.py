import day6 as day

LIGHTS = day.parse_lights("""7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""")


def test_middle():
    assert len(LIGHTS.edges) == 12
    assert len(LIGHTS.nodes) == 9
    assert day.middle(LIGHTS) == 6
