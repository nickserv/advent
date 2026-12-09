import pytest

import day8 as day

SEED, START, LENGTH = "abcde", 60, 8


def test_password():
    assert day.password(SEED, START, LENGTH) == "dceacbed"


@pytest.mark.slow
def test_password_long():
    assert day.password(SEED, START + day.LONG_OFFSET, LENGTH) == "edebcaac"
