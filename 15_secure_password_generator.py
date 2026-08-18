#!/usr/bin/env python3
"""Generate cryptographically secure random passwords."""

import argparse
import secrets
import string


def generate(length: int) -> str:
    if length < 4:
        raise ValueError("Length must be at least 4.")

    pools = [
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        "!@#$%^&*()-_=+",
    ]
    password = [secrets.choice(pool) for pool in pools]
    all_chars = "".join(pools)
    password.extend(secrets.choice(all_chars) for _ in range(length - 4))

    # Secure Fisher-Yates shuffle using secrets.
    for i in range(len(password) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        password[i], password[j] = password[j], password[i]

    return "".join(password)


def main():
    parser = argparse.ArgumentParser(description="Generate a secure random password.")
    parser.add_argument("-l", "--length", type=int, default=16)
    args = parser.parse_args()

    try:
        print(generate(args.length))
    except ValueError as exc:
        raise SystemExit(str(exc))


if __name__ == "__main__":
    main()
