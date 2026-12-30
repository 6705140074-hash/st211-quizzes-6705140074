from bank import BankAccount


def test_deposit():
    account = BankAccount(200)

    result = account.deposit(80)

    assert result == 280