#!/usr/bin/env python3
"""Cross-platform host availability checker using the system ping command."""

import argparse
import platform
import subprocess


def main():
    parser = argparse.ArgumentParser(description="Check whether a host responds to ping.")
    parser.add_argument("host")
    args = parser.parse_args()

    flag = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", flag, "1", args.host]

    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode == 0:
        print(f"[+] {args.host} is reachable.")
    else:
        print(f"[-] No ping response from {args.host}.")


if __name__ == "__main__":
    main()
