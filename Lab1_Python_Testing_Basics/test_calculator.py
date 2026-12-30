from calculator import add, divide


def test_add():
    assert add(5, 7) == 12
    assert add(-5, 5) == 0
    assert add(0, 8) == 8


def test_divide():
    assert divide(12, 3) == 4
    assert divide(15, 2) == 7.5
    assert divide(-8, 2) == -4