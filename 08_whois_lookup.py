#!/usr/bin/env python3
"""Simple WHOIS lookup client using a WHOIS server over TCP."""

import argparse
import socket


def whois_query(domain: str, server: str = "whois.iana.org") -> str:
    with socket.create_connection((server, 43), timeout=8) as sock:
        sock.sendall((domain + "\r\n").encode())
        chunks = []
        while True:
            data = sock.recv(4096)
            if not data:
                break
            chunks.append(data)
    return b"".join(chunks).decode(errors="replace")


def main():
    parser = argparse.ArgumentParser(description="Basic WHOIS query.")
    parser.add_argument("domain")
    args = parser.parse_args()

    try:
        print(whois_query(args.domain))
    except OSError as exc:
        raise SystemExit(f"WHOIS query failed: {exc}")


if __name__ == "__main__":
    main()
