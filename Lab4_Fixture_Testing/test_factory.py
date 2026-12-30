import pytest
from bank import BankAccount


@pytest.fixture
def make_account():
    def create(balance):
        return BankAccount(balance)

    return create


def test_small_account(make_account):
    account = make_account(200)
    assert account.balance == 200


def test_large_account(make_account):
    account = make_account(2000)
    assert account.balance == 2000


def test_multiple_accounts(make_account):
    a = make_account(300)
    b = make_account(500)

    a.deposit(50)

    assert a.balance == 350
    assert b.balance == 500