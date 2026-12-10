from dataclasses import dataclass
from typing import Self

from utils import read_input

LONG_OFFSET = 10**14


@dataclass(slots=True)
class Password:
    seed: str
    start: int
    length: int

    @classmethod
    def parse(cls, string: str) -> Self:
        seed, start, length = (
            line.rsplit(maxsplit=1)[1] for line in string.splitlines()
        )
        return cls(seed, int(start), int(length))

    def generate(self) -> str:
        result = self.seed
        end = self.start - 1 + self.length
        step = 0
        while len(result) < end:
            result += result[step : step * 2 + 1][::-1]
            step += 1
        return result[self.start - 1 : end]


if __name__ == "__main__":
    password = Password.parse(read_input(8))
    print(password.generate())
    password.start += LONG_OFFSET
    print(password.generate())
