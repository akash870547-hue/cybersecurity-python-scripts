#!/usr/bin/env python3
"""Grab a service banner from an authorized TCP service."""

import argparse
import socket


def main():
    parser = argparse.ArgumentParser(description="Basic TCP banner grabber.")
    parser.add_argument("host")
    parser.add_argument("port", type=int)
    parser.add_argument("-t", "--timeout", type=float, default=3)
    args = parser.parse_args()

    sock = socket.socket()
    sock.settimeout(args.timeout)
    try:
        sock.connect((args.host, args.port))
        try:
            sock.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
        except OSError:
            pass
        data = sock.recv(2048)
        print(data.decode(errors="replace").strip())
    except Exception as exc:
        print(f"Connection failed: {exc}")
    finally:
        sock.close()


if __name__ == "__main__":
    main()
