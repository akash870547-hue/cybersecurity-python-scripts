#!/usr/bin/env python3
"""Simple wordlist-based DNS subdomain finder."""

import argparse
import socket
from concurrent.futures import ThreadPoolExecutor


def resolve(subdomain: str):
    try:
        return subdomain, socket.gethostbyname(subdomain)
    except socket.gaierror:
        return subdomain, None


def main():
    parser = argparse.ArgumentParser(description="Find resolvable subdomains.")
    parser.add_argument("domain")
    parser.add_argument("-w", "--wordlist", required=True)
    parser.add_argument("-t", "--threads", type=int, default=20)
    args = parser.parse_args()

    with open(args.wordlist, encoding="utf-8", errors="ignore") as file:
        words = [line.strip() for line in file if line.strip()]

    names = [f"{word}.{args.domain}" for word in words]
    with ThreadPoolExecutor(max_workers=args.threads) as pool:
        for hostname, ip in pool.map(resolve, names):
            if ip:
                print(f"[+] {hostname:<35} {ip}")


if __name__ == "__main__":
    main()
