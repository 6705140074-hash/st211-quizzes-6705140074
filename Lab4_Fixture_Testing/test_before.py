from bank import BankAccount


def test_deposit():
    account = BankAccount(200)
    account.deposit(50)
    assert account.balance == 250


def test_withdraw():
    account = BankAccount(200)
    account.withdraw(30)
    assert account.balance == 170