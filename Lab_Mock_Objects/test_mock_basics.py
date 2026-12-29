from unittest.mock import Mock


def test_mock_basics():
    mock = Mock()

    result = mock.calculate(10, 20)

    print(result)

    assert isinstance(result, Mock)