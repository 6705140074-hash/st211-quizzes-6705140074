from unittest.mock import Mock


def test_comparison():
    mock = Mock()

    mock.fetch.return_value = "HELLO"

    assert mock.fetch("hello") == "HELLO"
    assert mock.fetch("world") == "HELLO"

    mock.fetch.side_effect = str.upper

    assert mock.fetch("hello") == "HELLO"
    assert mock.fetch("world") == "WORLD"