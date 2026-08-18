#!/usr/bin/env python3
"""Count common protocols in a PCAP using Scapy."""

import argparse
from collections import Counter

try:
    from scapy.all import rdpcap, IP, TCP, UDP, ICMP, ARP, DNS
except ImportError:
    raise SystemExit("Install dependency first: pip install scapy")


def main():
    parser = argparse.ArgumentParser(description="Count protocols in a PCAP file.")
    parser.add_argument("pcap")
    args = parser.parse_args()

    try:
        packets = rdpcap(args.pcap)
    except Exception as exc:
        raise SystemExit(f"Could not read PCAP: {exc}")

    counts = Counter()

    for packet in packets:
        if packet.haslayer(ARP):
            counts["ARP"] += 1
        if packet.haslayer(IP):
            counts["IP"] += 1
        if packet.haslayer(TCP):
            counts["TCP"] += 1
        if packet.haslayer(UDP):
            counts["UDP"] += 1
        if packet.haslayer(ICMP):
            counts["ICMP"] += 1
        if packet.haslayer(DNS):
            counts["DNS"] += 1

    print(f"Packets analyzed: {len(packets)}")
    print("\nProtocol counts:")
    for protocol, count in counts.most_common():
        print(f"{protocol:6} {count}")


if __name__ == "__main__":
    main()
