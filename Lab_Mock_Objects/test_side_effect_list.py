from unittest.mock import Mock


def test_side_effect_list():
    mock = Mock()

    mock.get_data.side_effect = [10, 20, 30]

    assert mock.get_data() == 10
    assert mock.get_data() == 20
    assert mock.get_data() == 30