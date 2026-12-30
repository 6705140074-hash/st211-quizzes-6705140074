import pytest
from unittest.mock import patch
from weather import describe_weather


@pytest.mark.parametrize("temperature, expected", [
    (-8, "Freezing"),
    (0, "Cold"),
    (10, "Cold"),
    (15, "Pleasant"),
    (20, "Pleasant"),
    (25, "Hot"),
    (35, "Hot")
])
def test_weather_categories(temperature, expected):
    with patch("weather.get_temperature",
               return_value=temperature):
        assert describe_weather() == expected