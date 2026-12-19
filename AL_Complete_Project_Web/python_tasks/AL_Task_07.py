"""Ascent Labs - Task 7: Password Strength Checker and Generator."""

import getpass
import secrets
import string

SYMBOLS = "!@#$%^&*()-_=+[]{}:;,.?/"
CONFUSING = "O0oIl1|`'\""


def analyse_password(password):
    """Return a score, strength label, and useful feedback for a password."""
    if not password:
        return 0, "Very weak", ["Enter a password to check it."]

    score = 0
    feedback = []

    if len(password) >= 16:
        score += 40
    elif len(password) >= 12:
        score += 32
        feedback.append("Use 16 or more characters for extra protection.")
    elif len(password) >= 8:
        score += 22
        feedback.append("Try a longer password (12–16 characters).")
    else:
        score += min(15, len(password) * 2)
        feedback.append("Use at least 8 characters; 12 or more is better.")

    checks = [
        (any(ch.islower() for ch in password), "Add lowercase letters."),
        (any(ch.isupper() for ch in password), "Add uppercase letters."),
        (any(ch.isdigit() for ch in password), "Add numbers."),
        (any(not ch.isalnum() and not ch.isspace() for ch in password), "Add a symbol such as !, # or @."),
    ]
    for passed, tip in checks:
        if passed:
            score += 15
        else:
            feedback.append(tip)

    if len(set(password)) >= min(10, len(password)):
        score += 10
    else:
        feedback.append("Avoid repeating the same characters too often.")

    common_parts = ("password", "123456", "qwerty", "admin", "letmein")
    if any(part in password.casefold() for part in common_parts):
        score = max(0, score - 25)
        feedback.append("Avoid common words and keyboard patterns.")

    score = min(100, score)
    if score >= 85:
        strength = "Strong"
    elif score >= 65:
        strength = "Good"
    elif score >= 40:
        strength = "Fair"
    else:
        strength = "Weak"

    if not feedback:
        feedback.append("Good mix of length and character types. Keep it private.")

    return score, strength, feedback


def build_character_pool(use_lower, use_upper, use_digits, use_symbols, exclude_confusing):
    """Build the characters allowed in a generated password."""
    pools = []
    if use_lower:
        pools.append(string.ascii_lowercase)
    if use_upper:
        pools.append(string.ascii_uppercase)
    if use_digits:
        pools.append(string.digits)
    if use_symbols:
        pools.append(SYMBOLS)

    if exclude_confusing:
        pools = ["".join(ch for ch in pool if ch not in CONFUSING) for pool in pools]

    pools = [pool for pool in pools if pool]
    return pools


def generate_password(length, pools):
    """Create a random password that contains at least one char from each pool."""
    if not 8 <= length <= 128:
        raise ValueError("Password length must be between 8 and 128.")
    if not pools:
        raise ValueError("Select at least one character type.")
    if length < len(pools):
        raise ValueError("Password length is too short for the selected character types.")

    all_characters = "".join(pools)
    password_chars = [secrets.choice(pool) for pool in pools]
    password_chars.extend(secrets.choice(all_characters) for _ in range(length - len(password_chars)))
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def ask_yes_no(prompt, default=True):
    """Read a yes/no answer with a sensible default."""
    default_text = "Y/n" if default else "y/N"
    while True:
        answer = input(f"{prompt} ({default_text}): ").strip().casefold()
        if not answer:
            return default
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Please enter y or n.")


def check_password():
    password = getpass.getpass("Enter a password to check (input is hidden): ")
    score, strength, feedback = analyse_password(password)
    print(f"\nStrength: {strength} ({score}/100)")
    for item in feedback:
        print(f"- {item}")
    print("\nYour password is checked locally and is not saved by this program.")


def create_password():
    while True:
        try:
            length = int(input("Password length (8-128): ").strip())
            if not 8 <= length <= 128:
                print("Choose a length from 8 to 128.")
                continue
            break
        except ValueError:
            print("Enter a whole number, such as 16.")

    use_lower = ask_yes_no("Include lowercase letters", True)
    use_upper = ask_yes_no("Include uppercase letters", True)
    use_digits = ask_yes_no("Include numbers", True)
    use_symbols = ask_yes_no("Include symbols", True)
    exclude_confusing = ask_yes_no("Exclude confusing characters (O, 0, I, l, 1)", True)

    pools = build_character_pool(use_lower, use_upper, use_digits, use_symbols, exclude_confusing)
    if not pools:
        print("Choose at least one character type. No password was generated.")
        return
    if length < len(pools):
        print("The selected length is too short for all selected character types.")
        return

    password = generate_password(length, pools)
    score, strength, _feedback = analyse_password(password)
    print("\nYour new password:")
    print(password)
    print(f"Estimated strength: {strength} ({score}/100)")
    print("Save it in a trusted password manager. Do not share it in chat or email.")


def main():
    print("=" * 48)
    print("       PASSWORD CHECKER & GENERATOR")
    print("=" * 48)

    while True:
        print("\n1. Check a password")
        print("2. Generate a secure password")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            check_password()
        elif choice == "2":
            create_password()
        elif choice == "3":
            print("Thanks for using the password tool. Goodbye!")
            break
        else:
            print("Please choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
