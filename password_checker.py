"""
Password Strength Checker
Cyber Security Minor Project - Topgrade Innovations

This program checks password characteristics locally.
It does not save, transmit, or store the password.
"""

import re
import getpass


def check_password_strength(password):
    """Return a score, strength label, and improvement suggestions."""
    checks = {
        "At least 8 characters long": len(password) >= 8,
        "Contains an uppercase letter (A-Z)": bool(re.search(r"[A-Z]", password)),
        "Contains a lowercase letter (a-z)": bool(re.search(r"[a-z]", password)),
        "Contains a number (0-9)": bool(re.search(r"\d", password)),
        "Contains a special character": bool(re.search(r"[^A-Za-z0-9]", password)),
    }

    score = sum(checks.values())

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    suggestions = []
    for rule, passed in checks.items():
        if not passed:
            suggestions.append(rule)

    return checks, score, strength, suggestions


def main():
    print("=" * 48)
    print("         PASSWORD STRENGTH CHECKER")
    print("=" * 48)
    print("Your password is checked locally and is not saved.")
    print("Tip: Do not use a real password for a project demo.")
    print()

    password = getpass.getpass("Enter a test password (input hidden): ")

    checks, score, strength, suggestions = check_password_strength(password)

    print("\n--- CHECK RESULTS ---")
    for rule, passed in checks.items():
        status = "PASS" if passed else "NOT MET"
        print(f"{status:8} - {rule}")

    print(f"\nStrength: {strength} ({score}/5 rules satisfied)")

    if suggestions:
        print("\nSuggestions to improve your password:")
        for suggestion in suggestions:
            print(f"- {suggestion}")
    else:
        print("\nGreat! Your password meets all five checks.")

    print("\nNote: This is a basic educational checker, not a guarantee")
    print("that a password is impossible to guess.")


if __name__ == "__main__":
    main()