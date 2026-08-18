#!/usr/bin/env python3
"""Basic password strength checker. Educational use only."""

import argparse
import re


def check_password(password: str) -> tuple[int, list[str]]:
    score = 0
    suggestions = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters; 12+ is better.")

    checks = [
        (r"[a-z]", "lowercase letters"),
        (r"[A-Z]", "uppercase letters"),
        (r"\d", "numbers"),
        (r"[^A-Za-z0-9]", "special characters"),
    ]

    for pattern, label in checks:
        if re.search(pattern, password):
            score += 1
        else:
            suggestions.append(f"Add {label}.")

    if re.search(r"(.)\1{2,}", password):
        score -= 1
        suggestions.append("Avoid repeated characters.")

    common = {"password", "password123", "qwerty", "admin", "12345678"}
    if password.lower() in common:
        score = 0
        suggestions.append("Avoid common passwords.")

    return max(0, min(score, 6)), suggestions


def main():
    parser = argparse.ArgumentParser(description="Check password strength locally.")
    parser.add_argument("password", nargs="?", help="Password to check.")
    args = parser.parse_args()

    password = args.password
    if password is None:
        password = input("Password: ")

    score, suggestions = check_password(password)
    labels = ["Very Weak", "Weak", "Fair", "Good", "Strong", "Strong", "Very Strong"]

    print(f"\nStrength: {labels[score]} ({score}/6)")
    if suggestions:
        print("Suggestions:")
        for item in suggestions:
            print(f"  - {item}")


if __name__ == "__main__":
    main()
