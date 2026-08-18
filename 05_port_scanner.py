#!/usr/bin/env python3
"""Simple TCP connect port scanner for systems you are authorized to test."""

import argparse
import socket


def scan(host: str, start: int, end: int, timeout: float):
    try:
        ip = socket.gethostbyname(host)
    except socket.gaierror as exc:
        raise SystemExit(f"Could not resolve host: {exc}")

    print(f"Target: {host} ({ip})")
    for port in range(start, end + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        try:
            if sock.connect_ex((ip, port)) == 0:
                print(f"[+] {port:5}/tcp OPEN")
        finally:
            sock.close()


def main():
    parser = argparse.ArgumentParser(description="Basic TCP connect scanner.")
    parser.add_argument("host")
    parser.add_argument("-s", "--start", type=int, default=1)
    parser.add_argument("-e", "--end", type=int, default=1024)
    parser.add_argument("-t", "--timeout", type=float, default=0.5)
    args = parser.parse_args()

    if not (1 <= args.start <= args.end <= 65535):
        raise SystemExit("Invalid port range.")
    scan(args.host, args.start, args.end, args.timeout)


if __name__ == "__main__":
    main()
