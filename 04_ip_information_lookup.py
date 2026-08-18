#!/usr/bin/env python3
"""Look up basic information about an IP address using a public API."""

import argparse
import ipaddress
import json
import urllib.request


def lookup(ip: str) -> dict:
    ipaddress.ip_address(ip)  # Validate first.
    with urllib.request.urlopen(f"https://ipwho.is/{ip}", timeout=8) as response:
        return json.load(response)


def main():
    parser = argparse.ArgumentParser(description="Basic IP information lookup.")
    parser.add_argument("ip", help="IPv4/IPv6 address.")
    args = parser.parse_args()

    try:
        data = lookup(args.ip)
        for key in ("ip", "type", "continent", "country", "region", "city", "isp", "org"):
            if key in data:
                print(f"{key:10}: {data[key]}")
    except Exception as exc:
        raise SystemExit(f"Lookup failed: {exc}")


if __name__ == "__main__":
    main()
