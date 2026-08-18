#!/usr/bin/env python3
"""Decode and inspect a JWT without verifying its signature.

This tool does NOT validate whether the token is trustworthy.
"""

import argparse
import base64
import json
import time


def decode_part(value: str):
    padded = value + "=" * (-len(value) % 4)
    return json.loads(base64.urlsafe_b64decode(padded.encode()).decode())


def main():
    parser = argparse.ArgumentParser(description="Inspect JWT header and payload.")
    parser.add_argument("token")
    args = parser.parse_args()

    parts = args.token.split(".")
    if len(parts) != 3:
        raise SystemExit("Invalid JWT structure. Expected header.payload.signature.")

    try:
        header = decode_part(parts[0])
        payload = decode_part(parts[1])
    except Exception as exc:
        raise SystemExit(f"Could not decode JWT: {exc}")

    print("=== HEADER ===")
    print(json.dumps(header, indent=2))

    print("\n=== PAYLOAD ===")
    print(json.dumps(payload, indent=2))

    if "exp" in payload:
        try:
            remaining = int(payload["exp"]) - int(time.time())
            print(f"\nExpiration: {'valid' if remaining > 0 else 'expired'}")
        except (TypeError, ValueError):
            print("\nExpiration: invalid format")

    print("\nNOTE: Decoding a JWT does not prove its signature or claims are valid.")


if __name__ == "__main__":
    main()
