import day8 as day

ARGS = "abcde", 60, 8


def test_password():
    assert day.password(*ARGS) == "dceacbed"


def test_password_long():
    assert day.password(*ARGS, long=True) == "edebcaac"
