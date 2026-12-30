from calculator import add, divide


def test_add():
    # Arrange
    a, b = 4, 6

    # Act
    result = add(a, b)

    # Assert
    assert result == 10


def test_divide():
    a, b = 20, 4
    result = divide(a, b)

    assert result == 5