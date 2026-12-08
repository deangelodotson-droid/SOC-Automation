#!/usr/bin/env python3

import ipaddress
import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ASSET_FILE = BASE_DIR / "config" / "assets.json"


def load_assets():
    with open(ASSET_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def enrich_ip(ip_string):
    try:
        ip = ipaddress.ip_address(ip_string)

        if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped:
            ip = ip.ipv4_mapped

        normalized_ip = str(ip)

        if ip.is_loopback:
            classification = "LOOPBACK"
        elif ip.is_private:
            classification = "PRIVATE"
        elif ip.is_global:
            classification = "PUBLIC"
        else:
            classification = "RESERVED_OR_SPECIAL"

        assets = load_assets()
        asset = assets.get(normalized_ip)

        return {
            "original_ip": ip_string,
            "normalized_ip": normalized_ip,
            "classification": classification,
            "known_asset": asset if asset else "UNKNOWN",
            "public_reputation_lookup": classification == "PUBLIC"
        }

    except ValueError:
        return {
            "original_ip": ip_string,
            "error": "Invalid IP address"
        }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 ip_enrichment.py <IP_ADDRESS>")
        sys.exit(1)

    try:
        result = enrich_ip(sys.argv[1])
        print(json.dumps(result, indent=4))
    except (OSError, json.JSONDecodeError) as error:
        print(json.dumps({"error": f"Asset inventory unavailable: {error}"}))
        sys.exit(1)
