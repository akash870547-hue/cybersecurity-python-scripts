#!/usr/bin/env python3
"""Generate common hashes and identify likely hash formats."""

import argparse
import hashlib
import re


PATTERNS = {
    "MD5": r"^[a-fA-F0-9]{32}$",
    "SHA-1": r"^[a-fA-F0-9]{40}$",
    "SHA-256": r"^[a-fA-F0-9]{64}$",
    "SHA-512": r"^[a-fA-F0-9]{128}$",
}


def generate(value: str) -> dict[str, str]:
    data = value.encode()
    return {
        "MD5": hashlib.md5(data).hexdigest(),
        "SHA1": hashlib.sha1(data).hexdigest(),
        "SHA256": hashlib.sha256(data).hexdigest(),
        "SHA512": hashlib.sha512(data).hexdigest(),
    }


def identify(value: str) -> list[str]:
    return [name for name, pattern in PATTERNS.items() if re.fullmatch(pattern, value)]


def main():
    parser = argparse.ArgumentParser(description="Generate and identify common hashes.")
    parser.add_argument("value", help="Text to hash or an existing hash to identify.")
    parser.add_argument("--identify-only", action="store_true")
    args = parser.parse_args()

    if args.identify_only:
        matches = identify(args.value.strip())
        print("Possible formats:", ", ".join(matches) if matches else "Unknown")
        return

    print("Hashes:")
    for name, digest in generate(args.value).items():
        print(f"{name:8} {digest}")

    matches = identify(args.value.strip())
    if matches:
        print("\nInput looks like:", ", ".join(matches))


if __name__ == "__main__":
    main()
