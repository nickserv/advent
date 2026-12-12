from abc import ABC, abstractmethod
from collections.abc import Iterable
from dataclasses import dataclass
from functools import reduce
from typing import cast

from utils import parse_lines, read_input


@dataclass(frozen=True, slots=True)
class Instruction(ABC):
    x: int

    @abstractmethod
    def execute(self, acc: int) -> int: ...


@dataclass(frozen=True, slots=True)
class AdditionInstruction(Instruction):
    def execute(self, acc: int) -> int:
        return acc + self.x


@dataclass(frozen=True, slots=True)
class SubtractionInstruction(Instruction):
    def execute(self, acc: int) -> int:
        return self.x - acc


type SimpleInstruction = AdditionInstruction | SubtractionInstruction


@dataclass(frozen=True, slots=True)
class ConditionalInstruction(Instruction):
    greater_than: bool
    child: SimpleInstruction

    def execute(self, acc: int) -> int:
        if (self.greater_than and acc > self.x) or (
            not self.greater_than and acc < self.x
        ):
            return self.child.execute(acc)
        return acc


def execute_instructions(instructions: Iterable[Instruction], acc: int) -> int:
    return reduce(lambda acc, instruction: instruction.execute(acc), instructions, acc)


def parse_instruction(string: str) -> Instruction:
    tokens = string.split()
    assert tokens[0] == "acc"
    assert tokens[1] == "="
    if len(tokens) == 9 and tokens[5] == "if":
        assert tokens[6] == "acc"
        return ConditionalInstruction(
            int(tokens[8]),
            tokens[7] == ">",
            cast(SimpleInstruction, parse_instruction(" ".join(tokens[0:5]))),
        )
    if len(tokens) == 5:
        if tokens[3] == "+":
            assert tokens[2] == "acc"
            return AdditionInstruction(int(tokens[4]))
        if tokens[3] == "-":
            assert tokens[4] == "acc"
            return SubtractionInstruction(int(tokens[2]))
    raise ValueError(f"Invalid instruction {string!r}")


if __name__ == "__main__":
    instructions = parse_lines(parse_instruction, read_input(11))
    print(execute_instructions(instructions, 2026))
