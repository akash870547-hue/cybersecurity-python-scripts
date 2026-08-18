#!/usr/bin/env python3
"""Fetch and summarize robots.txt directives."""

import argparse
import urllib.request
from urllib.parse import urljoin


def main():
    parser = argparse.ArgumentParser(description="Analyze a site's robots.txt.")
    parser.add_argument("url", help="Base URL, e.g. https://example.com")
    args = parser.parse_args()

    base = args.url.rstrip("/") + "/"
    robots_url = urljoin(base, "robots.txt")

    request = urllib.request.Request(
        robots_url, headers={"User-Agent": "CyberLab-RobotsAnalyzer/1.0"}
    )

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            text = response.read().decode(errors="replace")
    except Exception as exc:
        raise SystemExit(f"Could not retrieve robots.txt: {exc}")

    print(f"Source: {robots_url}\n")
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        print(line)


if __name__ == "__main__":
    main()
