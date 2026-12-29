import pytest
from calculator import divide


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(12, 0)


def test_error_message():
    with pytest.raises(ValueError, match="Division by zero is not allowed"):
        divide(8, 0)