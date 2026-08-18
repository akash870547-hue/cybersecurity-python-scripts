#!/usr/bin/env python3
"""Base64 encoder/decoder."""

import argparse
import base64


def main():
    parser = argparse.ArgumentParser(description="Encode or decode Base64 text.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-e", "--encode", help="Text to encode.")
    group.add_argument("-d", "--decode", help="Base64 text to decode.")
    args = parser.parse_args()

    if args.encode is not None:
        result = base64.b64encode(args.encode.encode()).decode()
    else:
        try:
            result = base64.b64decode(args.decode, validate=True).decode()
        except (ValueError, UnicodeDecodeError) as exc:
            raise SystemExit(f"Invalid Base64 input: {exc}")

    print(result)


if __name__ == "__main__":
    main()
