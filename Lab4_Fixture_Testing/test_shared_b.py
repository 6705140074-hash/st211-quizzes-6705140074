def test_user_count(sample_users):
    assert len(sample_users) == 3


def test_admin_role(sample_users):
    assert sample_users[0]["role"] == "admin"


def test_funded_withdrawal(funded_account):
    funded_account.withdraw(300)

    assert funded_account.balance == 700