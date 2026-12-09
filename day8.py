from dataclasses import dataclass

from utils import read_input

LONG_OFFSET = 10**14


@dataclass(slots=True)
class PasswordSettings:
    seed: str
    start: int
    length: int

    @staticmethod
    def parse(string: str) -> PasswordSettings:
        seed, start, length = (
            line.rsplit(maxsplit=1)[1] for line in string.splitlines()
        )
        return PasswordSettings(seed, int(start), int(length))


def password(settings: PasswordSettings) -> str:
    result = settings.seed
    end = settings.start - 1 + settings.length
    step = 0
    while len(result) < end:
        result += result[step : step * 2 + 1][::-1]
        step += 1
    return result[settings.start - 1 : end]


if __name__ == "__main__":
    settings = PasswordSettings.parse(read_input(8))
    print(password(settings))
    settings.start += LONG_OFFSET
    print(password(settings))
