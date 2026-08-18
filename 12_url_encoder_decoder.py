#!/usr/bin/env python3
"""URL encode/decode utility."""

import argparse
from urllib.parse import quote, unquote


def main():
    parser = argparse.ArgumentParser(description="URL encoder/decoder.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-e", "--encode")
    group.add_argument("-d", "--decode")
    args = parser.parse_args()

    if args.encode is not None:
        print(quote(args.encode, safe=""))
    else:
        print(unquote(args.decode))


if __name__ == "__main__":
    main()
