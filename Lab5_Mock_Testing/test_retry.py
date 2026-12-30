import pytest
from unittest.mock import Mock
from retry import charge_with_retry


def test_payment_retry_success():
    gateway = Mock()

    gateway.charge.side_effect = [
        ConnectionError("First attempt failed"),
        "APPROVED"
    ]

    assert charge_with_retry(gateway, 200) == "APPROVED"
    assert gateway.charge.call_count == 2


def test_all_attempts_fail():
    gateway = Mock()
    gateway.charge.side_effect = ConnectionError("Unavailable")

    with pytest.raises(ConnectionError):
        charge_with_retry(gateway, 200)

    assert gateway.charge.call_count == 3