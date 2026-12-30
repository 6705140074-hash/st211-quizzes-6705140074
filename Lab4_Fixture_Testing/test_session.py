import pytest


@pytest.fixture(scope="session")
def configuration():
    print("Loading configuration")
    return {"environment": "testing", "active": True}


def test_environment(configuration):
    assert configuration["environment"] == "testing"


def test_configuration_active(configuration):
    assert configuration["active"] is True