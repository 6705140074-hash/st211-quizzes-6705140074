import pytest


@pytest.fixture
def temp_file(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("Python testing")

    yield file

    file.unlink(missing_ok=True)


def test_file_exists(temp_file):
    assert temp_file.exists()


def test_file_content(temp_file):
    assert temp_file.read_text() == "Python testing"