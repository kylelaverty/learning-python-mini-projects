import math

import pytest
import password_generator

base_length = 16

# -------------------------------
# Charset + length tests
# -------------------------------


@pytest.mark.parametrize(
    "mode,expected_length,expected_allowed_chars,expected_disallowed_chars",
    [
        pytest.param(None, base_length,
                     password_generator.base_character_set, "", id="default"),
        pytest.param("simple", password_generator.simple_length, password_generator.simple_character_set,
                     password_generator.upper_chars + password_generator.special_chars + password_generator.ambiguous_chars, id="simple"),
        pytest.param("strong", password_generator.strong_length,
                     password_generator.strong_character_set, password_generator.special_chars, id="strong"),
        pytest.param("paranoid", password_generator.paranoid_length,
                     password_generator.paranoid_character_set, "", id="paranoid"),
    ]
)
def test_pick_charset_and_length_modes(mode: str, expected_length: int, expected_allowed_chars: str, expected_disallowed_chars: str):
    kwargs = {mode: True} if mode else {}
    charset, length = password_generator._pick_charset_and_length(
        base_length, **kwargs)

    # Check length
    assert length == expected_length

    # Check allowed characters are present and disallowed characters are absent
    for ch in expected_allowed_chars:
        assert ch in charset
    for ch in expected_disallowed_chars:
        assert ch not in charset

# -------------------------------
# Entropy calculation test
# -------------------------------


def test_check_entropy_result():  # Validate entropy calculation
    charset = f"{password_generator.upper_chars}{password_generator.lower_chars}{password_generator.digit_chars}{password_generator.special_chars}{password_generator.ambiguous_chars}"
    password = "+69;]r"
    entropy = password_generator._calculate_entropy(
        len(password), len(set(charset)))
    assert round(entropy, 2) == 38.85

# -------------------------------
# Run function tests (password generation)
# -------------------------------


@pytest.mark.parametrize(
    "cli_args,expected_length,expected_allowed_chars,expected_disallowed_chars",
    [
        pytest.param([], base_length,
                     password_generator.base_character_set, "", id="default"),
        pytest.param(["-l", "35"], 35,
                     password_generator.base_character_set, "", id="custom_length_35"),
        pytest.param(["--simple"], password_generator.simple_length,
                     password_generator.simple_character_set,
                     password_generator.upper_chars + password_generator.special_chars + password_generator.ambiguous_chars, id="mode_simple"),
        pytest.param(["--strong"], password_generator.strong_length,
                     password_generator.strong_character_set,
                     password_generator.special_chars, id="mode_strong"),
        pytest.param(["--paranoid"], password_generator.paranoid_length,
                     password_generator.paranoid_character_set,
                     "", id="mode_paranoid"),
        pytest.param(["--no-upper"], base_length,
                     password_generator.lower_chars + password_generator.digit_chars +
                     password_generator.special_chars + password_generator.ambiguous_chars,
                     password_generator.upper_chars, id="flag_no_upper"),
        pytest.param(["--no-lower"], base_length,
                     password_generator.upper_chars + password_generator.digit_chars +
                     password_generator.special_chars + password_generator.ambiguous_chars,
                     password_generator.lower_chars, id="flag_no_lower"),
        pytest.param(["--no-digits"], base_length,
                     password_generator.upper_chars + password_generator.lower_chars +
                     password_generator.special_chars + password_generator.ambiguous_chars,
                     password_generator.digit_chars, id="flag_no_digits"),
        pytest.param(["--no-symbols"], base_length,
                     password_generator.upper_chars + password_generator.lower_chars +
                     password_generator.digit_chars + password_generator.ambiguous_chars,
                     password_generator.special_chars, id="flag_no_symbols"),
        pytest.param(["--no-ambiguous"], base_length,
                     password_generator.upper_chars + password_generator.lower_chars +
                     password_generator.digit_chars + password_generator.special_chars,
                     password_generator.ambiguous_chars, id="flag_no_ambiguous"),
        pytest.param(["--no-upper", "--no-lower"], base_length,
                     password_generator.digit_chars + password_generator.special_chars +
                     password_generator.ambiguous_chars,
                     password_generator.upper_chars + password_generator.lower_chars, id="flags_no_upper_no_lower"),
    ]
)
def test_run_passwords(cli_args: list[str], expected_length: int, expected_allowed_chars: str, expected_disallowed_chars: str):
    password, entropy = password_generator.main(cli_args)
    assert isinstance(password, str)
    assert len(password) == expected_length
    assert entropy > 0

    # Check allowed characters are present and disallowed characters are absent
    assert all(ch in expected_allowed_chars for ch in password)
    assert all(ch not in expected_disallowed_chars for ch in password)

# -------------------------------
# Run function error tests
# -------------------------------


@pytest.mark.parametrize(
    "cli_args,error_message",
    [
        pytest.param(["-l", "0"], "length", id="length_zero"),
        pytest.param(["--simple", "--strong"],
                     "mutually exclusive", id="modes_mutually_exclusive"),
        pytest.param(["-nu", "-nl", "-nd", "-ns", "-na"],
                     "character type", id="all_char_types_excluded"),
    ]
)
def test_run_errors(cli_args, error_message):
    with pytest.raises(ValueError) as exc:
        password_generator.main(cli_args)
    assert error_message.lower() in str(exc.value).lower()
