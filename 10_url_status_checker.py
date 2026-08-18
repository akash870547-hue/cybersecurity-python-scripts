#!/usr/bin/env python3
"""Check HTTP status and basic response metadata for a URL."""

import argparse
import urllib.request
import urllib.error


def main():
    parser = argparse.ArgumentParser(description="Check URL status.")
    parser.add_argument("url")
    args = parser.parse_args()

    request = urllib.request.Request(
        args.url,
        headers={"User-Agent": "CyberLab-URLChecker/1.0"},
        method="GET",
    )

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            print("Status :", response.status)
            print("URL    :", response.geturl())
            print("Server :", response.headers.get("Server", "Not disclosed"))
            print("Length :", response.headers.get("Content-Length", "Unknown"))
    except urllib.error.HTTPError as exc:
        print("Status :", exc.code)
        print("Server :", exc.headers.get("Server", "Not disclosed"))
    except Exception as exc:
        raise SystemExit(f"Request failed: {exc}")


if __name__ == "__main__":
    main()
