import pytest
from bank import BankAccount


@pytest.fixture
def account():
    return BankAccount(200)


def test_deposit(account):
    account.deposit(50)
    assert account.balance == 250


def test_withdraw(account):
    account.withdraw(30)
    assert account.balance == 170