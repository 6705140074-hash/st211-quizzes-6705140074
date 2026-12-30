from unittest.mock import patch
from payment import PaymentGateway, OrderProcessor


def test_gateway_patch():
    gateway = PaymentGateway()

    with patch.object(gateway, "charge", return_value="APPROVED"):
        processor = OrderProcessor(gateway)
        result = processor.process(150)

    assert "APPROVED" in result