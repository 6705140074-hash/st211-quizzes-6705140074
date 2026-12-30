import pytest


@pytest.fixture(scope="function")
def function_fixture():
    print("Function fixture started")
    return "function"


@pytest.fixture(scope="module")
def module_fixture():
    print("Module fixture started")
    return "module"


def test_function_scope(function_fixture, module_fixture):
    assert function_fixture == "function"


def test_module_scope(function_fixture, module_fixture):
    assert module_fixture == "module"


def test_both_scopes(function_fixture, module_fixture):
    assert function_fixture != module_fixture