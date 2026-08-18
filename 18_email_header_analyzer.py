#!/usr/bin/env python3
"""Analyze common fields in a saved email header/message file."""

import argparse
from email import policy
from email.parser import BytesParser
from email.utils import parsedate_to_datetime


def main():
    parser = argparse.ArgumentParser(description="Inspect an email header file.")
    parser.add_argument("file", help="Saved .eml or raw email file.")
    args = parser.parse_args()

    try:
        with open(args.file, "rb") as file:
            message = BytesParser(policy=policy.default).parse(file)
    except OSError as exc:
        raise SystemExit(f"Could not read file: {exc}")

    print("From    :", message.get("From", "N/A"))
    print("To      :", message.get("To", "N/A"))
    print("Subject :", message.get("Subject", "N/A"))
    print("Date    :", message.get("Date", "N/A"))
    print("Message-ID:", message.get("Message-ID", "N/A"))

    date = message.get("Date")
    if date:
        try:
            print("Parsed date:", parsedate_to_datetime(date))
        except (TypeError, ValueError):
            pass

    print("\nReceived chain:")
    received = message.get_all("Received", [])
    for index, value in enumerate(received, 1):
        print(f"\n[{index}] {value}")


if __name__ == "__main__":
    main()
