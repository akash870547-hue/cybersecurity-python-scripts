#!/usr/bin/env python3
"""Educational Caesar and Vigenere cipher utility."""

import argparse
import string

ALPHABET = string.ascii_lowercase


def caesar(text: str, shift: int) -> str:
    result = []
    for char in text:
        if char.isalpha() and char.lower() in ALPHABET:
            base = ord("A") if char.isupper() else ord("a")
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)


def vigenere(text: str, key: str, decrypt: bool = False) -> str:
    key = "".join(c for c in key.lower() if c in ALPHABET)
    if not key:
        raise ValueError("Key must contain alphabetic characters.")

    result, index = [], 0
    for char in text:
        if char.isalpha() and char.lower() in ALPHABET:
            shift = ord(key[index % len(key)]) - ord("a")
            if decrypt:
                shift = -shift
            base = ord("A") if char.isupper() else ord("a")
            result.append(chr((ord(char) - base + shift) % 26 + base))
            index += 1
        else:
            result.append(char)
    return "".join(result)


def main():
    parser = argparse.ArgumentParser(description="Educational classical cipher tool.")
    parser.add_argument("cipher", choices=["caesar", "vigenere"])
    parser.add_argument("text")
    parser.add_argument("-k", "--key", default="3", help="Shift for Caesar or key for Vigenere.")
    parser.add_argument("--decrypt", action="store_true")
    args = parser.parse_args()

    if args.cipher == "caesar":
        shift = int(args.key)
        if args.decrypt:
            shift = -shift
        print(caesar(args.text, shift))
    else:
        print(vigenere(args.text, args.key, args.decrypt))


if __name__ == "__main__":
    main()
