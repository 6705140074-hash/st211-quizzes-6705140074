import pytest


@pytest.fixture
def make_user():
    users = []

    def create(name, role="user"):
        user = {
            "name": name,
            "role": role,
            "active": True
        }

        users.append(user)
        return user

    yield create

    users.clear()


def test_default_role(make_user):
    user = make_user("John")
    assert user["role"] == "user"


def test_custom_role(make_user):
    user = make_user("Mary", role="admin")
    assert user["role"] == "admin"