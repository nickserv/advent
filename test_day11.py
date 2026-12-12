import day11 as day
from utils import parse_lines

INSTRUCTIONS = parse_lines(
    day.parse_instruction,
    """
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
""".strip(),
)


def test_execute_instructions():
    assert day.execute_instructions(INSTRUCTIONS, 2026) == 3545
