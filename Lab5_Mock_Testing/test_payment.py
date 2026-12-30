import pytest
from unittest.mock import Mock
from payment import OrderProcessor


def test_successful_payment():
    gateway = Mock()
    gateway.charge.return_value = "SUCCESS-2026"

    processor = OrderProcessor(gateway)
    result = processor.process(300)

    assert result == "Order processed: SUCCESS-2026"


def test_invalid_payment():
    gateway = Mock()
    processor = OrderProcessor(gateway)

    with pytest.raises(ValueError):
        processor.process(-50)

    gateway.charge.assert_not_called()