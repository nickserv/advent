import day8 as day


def test_password():
    assert day.password("abcde", 60, 8) == "dceacbed"
