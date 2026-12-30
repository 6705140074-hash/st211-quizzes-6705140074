import pytest
from roman import roman_to_integer, integer_to_roman


def test_single_symbol():
    assert roman_to_integer("V") == 5


def test_addition():
    assert roman_to_integer("XV") == 15


def test_subtraction():
    assert roman_to_integer("IX") == 9


def test_large_number():
    assert roman_to_integer("MMXXVI") == 2026


def test_lowercase():
    assert roman_to_integer("xiv") == 14


def test_integer_to_roman():
    assert integer_to_roman(25) == "XXV"


def test_minimum():
    assert integer_to_roman(1) == "I"


def test_maximum():
    assert integer_to_roman(3999) == "MMMCMXCIX"


def test_empty_string():
    with pytest.raises(ValueError):
        roman_to_integer("")


def test_invalid_character():
    with pytest.raises(ValueError):
        roman_to_integer("ABC")


def test_invalid_repetition():
    with pytest.raises(ValueError):
        roman_to_integer("IIII")


def test_invalid_order():
    with pytest.raises(ValueError):
        roman_to_integer("IL")


def test_zero():
    with pytest.raises(ValueError):
        integer_to_roman(0)


def test_negative_number():
    with pytest.raises(ValueError):
        integer_to_roman(-5)


def test_above_maximum():
    with pytest.raises(ValueError):
        integer_to_roman(4000)