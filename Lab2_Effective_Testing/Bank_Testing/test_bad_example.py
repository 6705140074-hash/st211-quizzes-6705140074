from bank import BankAccount


def test_multiple_transactions():
    account = BankAccount(200)

    account.deposit(100)
    account.withdraw(50)
    account.deposit(20)

    assert account.balance == 270