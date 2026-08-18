#!/usr/bin/env python3
"""Check common HTTP security headers."""

import argparse
import urllib.request


HEADERS = {
    "Content-Security-Policy": "Helps restrict script/content sources.",
    "Strict-Transport-Security": "Enforces HTTPS in supporting browsers.",
    "X-Content-Type-Options": "Reduces MIME-sniffing risks.",
    "X-Frame-Options": "Helps control framing/clickjacking.",
    "Referrer-Policy": "Controls referrer information.",
    "Permissions-Policy": "Controls selected browser features.",
}


def main():
    parser = argparse.ArgumentParser(description="Inspect common HTTP security headers.")
    parser.add_argument("url")
    args = parser.parse_args()

    request = urllib.request.Request(
        args.url, headers={"User-Agent": "CyberLab-HeaderChecker/1.0"}, method="HEAD"
    )

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            headers = response.headers
            for name, description in HEADERS.items():
                value = headers.get(name)
                status = "PRESENT" if value else "MISSING"
                print(f"[{status:7}] {name}")
                if value:
                    print(f"          {value}")
                else:
                    print(f"          {description}")
    except Exception as exc:
        raise SystemExit(f"Request failed: {exc}")


if __name__ == "__main__":
    main()
