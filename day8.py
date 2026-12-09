def password(seed: str, start: int, length: int, long: bool = False) -> str:
    if long:
        start += 100000000000000
    result = seed
    end = start - 1 + length
    step = 0
    while len(result) < end:
        result += result[step : step * 2 + 1][::-1]
        step += 1
    return result[start - 1 : end]


if __name__ == "__main__":
    # TODO: Implement parser
    # Not really necessary for this day as the input is so simple and short, but it
    # could be good practice/setup for AoC input parsing in general.
    args = "krdhjtcf", 1589, 16

    print(password(*args))
    print(password(*args, long=True))
