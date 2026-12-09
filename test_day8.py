import pytest

import day8 as day

settings = day.PasswordSettings("abcde", 60, 8)


def test_password():
    assert day.password(settings) == "dceacbed"


@pytest.mark.slow
def test_password_long():
    settings.start += day.LONG_OFFSET
    assert day.password(settings) == "edebcaac"
