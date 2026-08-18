#!/usr/bin/env python3
"""Basic DNS lookup tool using Python's standard library."""

import argparse
import socket


def main():
    parser = argparse.ArgumentParser(description="Resolve a hostname.")
    parser.add_argument("hostname")
    args = parser.parse_args()

    try:
        canonical, aliases, addresses = socket.gethostbyname_ex(args.hostname)
        print("Canonical name:", canonical)
        print("Aliases:", ", ".join(aliases) if aliases else "None")
        print("Addresses:")
        for address in addresses:
            print("  -", address)
    except socket.gaierror as exc:
        raise SystemExit(f"DNS lookup failed: {exc}")


if __name__ == "__main__":
    main()
