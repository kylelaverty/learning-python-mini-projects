import argparse
import secrets
import math

# Default lengths for different modes
simple_length = 8
strong_length = 24
paranoid_length = 64

# Character sets
upper_chars = "ABCDEFGHJKLMNPQRSTUVWXYZ"
lower_chars = "abcdefghijkmnopqrstuvwxyz"
digit_chars = "23456789"
special_chars = "!@#$%^&*()-_=+[]{}|;:,.<>?/"
ambiguous_chars = "Il1O0"

base_character_set = upper_chars + lower_chars + \
    digit_chars + special_chars + ambiguous_chars
simple_character_set = lower_chars + digit_chars
strong_character_set = upper_chars + lower_chars + digit_chars + ambiguous_chars
paranoid_character_set = upper_chars + lower_chars + \
    digit_chars + special_chars + ambiguous_chars


def _validate_args(length: int, no_upper: bool, no_lower: bool, no_digits: bool, no_symbols: bool, no_ambiguous: bool, simple: bool = False, strong: bool = False, paranoid: bool = False):
    if length is None or length < 1:
        raise ValueError("Please provide a valid length for the password.")

    if (no_upper and no_lower and no_digits and no_symbols and no_ambiguous):
        raise ValueError("At least one character type must be included.")

    if simple + strong + paranoid > 1:
        raise ValueError(
            "--simple, --strong and --paranoid are mutually exclusive, please use only one.")


def _pick_charset_and_length(length: int, no_upper: bool = False, no_lower: bool = False, no_digits: bool = False, no_symbols: bool = False, no_ambiguous: bool = False, simple: bool = False, strong: bool = False, paranoid: bool = False) -> tuple[str, int]:
    # Setup the character set based on user preferences.
    # Ambiguous characters are excluded from the other sets and added separately.
    all_chars = ""

    if simple:
        return simple_character_set, simple_length
    elif strong:
        return strong_character_set, strong_length
    elif paranoid:
        return paranoid_character_set, paranoid_length
    else:
        if not no_upper:
            all_chars += upper_chars
        if not no_lower:
            all_chars += lower_chars
        if not no_digits:
            all_chars += digit_chars
        if not no_symbols:
            all_chars += special_chars
        if not no_ambiguous:
            all_chars += ambiguous_chars
        return all_chars, length


def _calculate_entropy(password_length: int, charset_size: int) -> float:
    return password_length * math.log2(charset_size)


def _generate_password(length: int, charset: str) -> str:
    if not charset:
        raise ValueError("Character set cannot be empty.")
    return ''.join(secrets.choice(charset) for _ in range(length))


def main(args_to_process=None):
    parser = argparse.ArgumentParser(description="Generate a secure password.")
    parser.add_argument(
        "-l", "--Length", help="Length of the password, this is overridden by --simple, --strong and --paranoid", type=int, default=16)
    parser.add_argument('-nu', '--no-upper', action='store_true',
                        help="Exclude uppercase letters")
    parser.add_argument('-nl', '--no-lower', action='store_true',
                        help="Exclude lowercase letters")
    parser.add_argument('-nd', '--no-digits',
                        action='store_true', help="Exclude digits")
    parser.add_argument('-ns', '--no-symbols',
                        action='store_true', help="Exclude special characters")
    parser.add_argument('-na', '--no-ambiguous', action='store_true',
                        help="Exclude ambiguous characters like 'I', 'l', '1', 'O', '0'")
    parser.add_argument('--simple', action='store_true',
                        help="Use simple password generation. --simple, --strong and --paranoid are mutually exclusive and override the character set and length arguments.")
    parser.add_argument('--strong', action='store_true',
                        help="Use strong password generation. --simple, --strong and --paranoid are mutually exclusive and override the character set and length arguments.")
    parser.add_argument('--paranoid', action='store_true',
                        help="Use paranoid password generation. --simple, --strong and --paranoid are mutually exclusive and override the character set and length arguments.")

    # if args_to_process is None, it defaults to sys.argv
    args = parser.parse_args(args_to_process)

    _validate_args(args.Length, args.no_upper, args.no_lower,
                   args.no_digits, args.no_symbols, args.no_ambiguous,
                   args.simple, args.strong, args.paranoid)

    all_chars, length = _pick_charset_and_length(args.Length, args.no_upper, args.no_lower,
                                                 args.no_digits, args.no_symbols, args.no_ambiguous,
                                                 args.simple, args.strong, args.paranoid)

    # Generate the password.
    password = _generate_password(length, all_chars)

    # Calculate and display the entropy of the generated password.
    entropy = _calculate_entropy(password_length=len(
        password), charset_size=len(set(all_chars)))

    print(f"Generated password: {password}")
    print(f"Password entropy: {entropy:.2f} bits")

    # Optionally return results for tests
    return password, entropy


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(str(e))
