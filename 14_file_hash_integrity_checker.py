#!/usr/bin/env python3
"""Calculate a file hash and optionally compare it to an expected digest."""

import argparse
import hashlib
from pathlib import Path


def file_hash(path: Path, algorithm: str = "sha256") -> str:
    digest = hashlib.new(algorithm)
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description="Check file integrity with a cryptographic hash.")
    parser.add_argument("file")
    parser.add_argument("-a", "--algorithm", choices=hashlib.algorithms_guaranteed, default="sha256")
    parser.add_argument("--expected")
    args = parser.parse_args()

    path = Path(args.file)
    if not path.is_file():
        raise SystemExit("File not found.")

    digest = file_hash(path, args.algorithm)
    print(f"{args.algorithm}: {digest}")

    if args.expected:
        print("MATCH" if digest.lower() == args.expected.lower() else "MISMATCH")


if __name__ == "__main__":
    main()
