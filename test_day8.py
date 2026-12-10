import pytest

import day8 as day

password = day.Password("abcde", 60, 8)


def test_password():
    assert password.generate() == "dceacbed"


@pytest.mark.slow
def test_password_long():
    password.start += day.LONG_OFFSET
    assert password.generate() == "edebcaac"
