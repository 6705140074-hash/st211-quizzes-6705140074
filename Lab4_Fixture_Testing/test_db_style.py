import pytest
import sqlite3


@pytest.fixture
def database():
    db = sqlite3.connect(":memory:")

    yield db

    db.close()


def test_database_connected(database):
    result = database.execute("SELECT 1").fetchone()

    assert result == (1,)