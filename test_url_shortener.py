import pytest
import url_shortener
import json
import string
from pathlib import Path

CODE_LENGTH = url_shortener.CODE_LENGTH
BASIC_URL = "https://example.com"
BASIC_CODE = "ABCDEFGH"


# -----------------------------
# Fixture for isolated storage
# -----------------------------
@pytest.fixture
def storage_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    tmp_file = tmp_path / "storage.json"
    monkeypatch.setattr(url_shortener, "STORAGE_FILE", tmp_file)
    return tmp_file


# -----------------------------
# Helper functions
# -----------------------------
def load_storage(file_path: Path) -> dict:
    if file_path.exists():
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


# -----------------------------
# Tests for _generate_code
# -----------------------------
def test_generate_code_length():
    generated_code = url_shortener._generate_code()
    assert len(
        generated_code) == CODE_LENGTH, "Generated code has incorrect length."


# -----------------------------
# Tests for _list_storage logging
# -----------------------------
def test_list_storage_logs(caplog: pytest.LogCaptureFixture, storage_file: Path):
    # Capture INFO and above logs, needed since basicConfig is in main()
    caplog.set_level("INFO")
    storage = {BASIC_CODE: BASIC_URL}
    url_shortener._list_storage(storage)
    assert f"{BASIC_CODE}: {BASIC_URL}" in caplog.text

    # Empty storage logs correctly
    caplog.clear()
    url_shortener._list_storage({})
    assert "No URLs have been shortened yet" in caplog.text


# -----------------------------
# Parameterized tests for run() command
# -----------------------------
@pytest.mark.parametrize(
    "argv,url_expected",
    [
        pytest.param(["shorten", BASIC_URL], BASIC_URL, id="basic"),
        pytest.param(["shorten", f"{BASIC_URL}/blarg?thing=something"],
                     f"{BASIC_URL}/blarg?thing=something", id="with_query")
    ]
)
def test_run_shorten(argv: list, url_expected: str, storage_file: Path):
    code = url_shortener.run(argv)
    stored = load_storage(storage_file)
    assert code in stored
    assert stored[code] == url_expected


@pytest.mark.parametrize(
    "argv,expected_value",
    [
        pytest.param(["resolve", BASIC_CODE], BASIC_URL, id="basic"),
        pytest.param(["resolve", "3BCDaF33"],
                     f"{BASIC_URL}?thing=something", id="with_query")
    ]
)
def test_run_resolve(argv: list, expected_value: str, storage_file: Path):
    # Pre-populate storage
    storage = {argv[1]: expected_value}
    url_shortener._save_storage(storage)

    resolved = url_shortener.run(["resolve", argv[1]])
    assert resolved == expected_value


def test_run_list(caplog: pytest.LogCaptureFixture, storage_file: Path):
    # Pre-populate storage
    storage = {BASIC_CODE: BASIC_URL}
    url_shortener._save_storage(storage)
    caplog.set_level("INFO")

    result = url_shortener.run(["list"])
    assert isinstance(result, dict)
    assert BASIC_CODE in result
    assert BASIC_URL in caplog.text


# -----------------------------
# Error handling tests
# -----------------------------
@pytest.mark.parametrize(
    "argv,error_msg",
    [
        pytest.param(["shorten", "invalid-url"],
                     "Invalid URL", id="invalid_url"),
        pytest.param(["resolve", "SHORT"],
                     f"Invalid code. Code must be {CODE_LENGTH} characters long", id="invalid_code"),
    ]
)
def test_run_errors(argv, error_msg, storage_file):
    with pytest.raises(ValueError) as exc:
        url_shortener.run(argv)
    assert error_msg.lower() in str(exc.value).lower()
