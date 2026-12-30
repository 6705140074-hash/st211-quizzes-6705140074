def test_addition():
    assert 3 + 4 == 7


def test_string():
    assert "python".upper() == "PYTHON"


def test_list_length():
    numbers = [10, 20, 30, 40]
    assert len(numbers) == 4