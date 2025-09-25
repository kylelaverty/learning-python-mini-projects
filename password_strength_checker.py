import math

minimum_uppercase = 0
minimum_lowercase = 0
minimum_special = 0
minimum_digits = 0
minimum_length = 8
minimum_entropy_bits = 30


def check_password_strength(user_password):

    password_length = len(user_password)

    if (check_length(password_length)):
        if (check_char_types(user_password, password_length)):
            if (check_entropy(user_password)):
                print("Password is strong.")
            else:
                print("Password is weak.")
    else:
        print("Password is too short.")


def check_length(password_length):
    return password_length >= minimum_length


def check_char_types(user_password, password_length):
    upper_chars, lower_chars, special_chars, digits = 0, 0, 0, 0

    for i in range(0, password_length):
        if (user_password[i].isupper()):
            upper_chars += 1
        elif (user_password[i].islower()):
            lower_chars += 1
        elif (user_password[i].isdigit()):
            digits += 1
        else:
            special_chars += 1

    if (upper_chars < minimum_uppercase):
        print(
            f"Password should contain at least {minimum_uppercase} uppercase letter.")
    if (lower_chars < minimum_lowercase):
        print(
            f"Password should contain at least {minimum_lowercase} lowercase letter.")
    if (special_chars < minimum_special):
        print(
            f"Password should contain at least {minimum_special} special character.")
    if (digits < minimum_digits):
        print(
            f"Password should contain at least {minimum_digits} digit.")

    return (upper_chars >= minimum_uppercase and lower_chars >= minimum_lowercase and
            special_chars >= minimum_special and digits >= minimum_digits)


def check_entropy(user_password):
    entropy = calculate_entropy(user_password)
    if entropy < minimum_entropy_bits:
        print(
            f"Password entropy is too low ({entropy:.2f} bits). Consider using a more complex password.")
        return False
    else:
        # Only output for interest sake
        print(f"Password entropy: {entropy:.2f} bits.")
    return True


def calculate_entropy(user_password):
    # Calculate the entropy of the password
    # This is a simple approximation
    unique_characters = len(set(user_password))
    entropy = math.log2(unique_characters ** len(user_password))
    return entropy


user_password = input('Enter your password: ')
check_password_strength(user_password)
