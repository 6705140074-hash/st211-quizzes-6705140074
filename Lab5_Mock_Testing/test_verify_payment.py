from unittest.mock import Mock
from payment import OrderProcessor


def test_correct_payment_amount():
    gateway = Mock()
    gateway.charge.return_value = "OK"

    processor = OrderProcessor(gateway)
    processor.process(450)

    gateway.charge.assert_called_once_with(450)