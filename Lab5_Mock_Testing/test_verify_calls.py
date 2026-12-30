from unittest.mock import Mock


def test_method_called():
    service = Mock()
    service.save("student")

    service.save.assert_called()


def test_method_called_once():
    service = Mock()
    service.update(101)

    service.update.assert_called_once_with(101)


def test_method_not_called():
    service = Mock()

    service.delete.assert_not_called()