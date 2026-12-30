import pytest
from bank import BankAccount


def test_deposit_increases_balance():
    account = BankAccount(200)
    account.deposit(100)

    assert account.balance == 300


def test_negative_deposit_raises_error():
    account = BankAccount(200)

    with pytest.raises(ValueError):
        account.deposit(-20)


def test_insufficient_balance_raises_error():
    account = BankAccount(200)

    with pytest.raises(ValueError):
        account.withdraw(500)


def test_withdraw_all_money_leaves_zero():
    account = BankAccount(200)
    account.withdraw(200)

    assert account.balance == 0