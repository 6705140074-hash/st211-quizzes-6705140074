import time
from unittest.mock import patch


def get_timestamp():
    return int(time.time())


def test_fixed_timestamp():
    with patch("time.time", return_value=2000000):
        assert get_timestamp() == 2000000