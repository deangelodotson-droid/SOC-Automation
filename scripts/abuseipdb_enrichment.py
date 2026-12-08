#!/usr/bin/env python3

import ipaddress
import json
import os
import sys
from pathlib import Path

try:
    import requests
except ImportError:
    print(json.dumps({
        "error": "Python requests library is not installed"
    }))
    sys.exit(1)


BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / "config" / "abuseipdb.env"

API_URL = "https://api.abuseipdb.com/api/v2/check"


def load_api_key():

    if not ENV_FILE.exists():
        raise FileNotFoundError(
            "AbuseIPDB configuration file not found"
        )

    with open(ENV_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.startswith("ABUSEIPDB_API_KEY="):
                return line.split("=", 1)[1].strip()

    raise ValueError("AbuseIPDB API key not configured")


def check_ip(ip_address):

    try:
        ip = ipaddress.ip_address(ip_address)

        if isinstance(ip, ipaddress.IPv6Address):
            if ip.ipv4_mapped:
                ip = ip.ipv4_mapped

        normalized_ip = str(ip)

    except ValueError:
        return {
            "original_ip": ip_address,
            "error": "Invalid IP address"
        }

    # Never submit non-global addresses to a public reputation API.
    if not ip.is_global:
        return {
            "ip_address": normalized_ip,
            "classification": "NON_PUBLIC",
            "lookup_performed": False,
            "reason": "IP address is not globally routable"
        }

    api_key = load_api_key()

    headers = {
        "Key": api_key,
        "Accept": "application/json"
    }

    parameters = {
        "ipAddress": normalized_ip,
        "maxAgeInDays": 90
    }

    try:
        response = requests.get(
            API_URL,
            headers=headers,
            params=parameters,
            timeout=10
        )

        response.raise_for_status()

        data = response.json().get("data", {})

        return {
            "ip_address": normalized_ip,
            "classification": "PUBLIC",
            "lookup_performed": True,
            "abuseipdb": {
                "abuse_confidence_score": data.get(
                    "abuseConfidenceScore"
                ),
                "total_reports": data.get(
                    "totalReports"
                ),
                "country_code": data.get(
                    "countryCode"
                ),
                "isp": data.get("isp"),
                "domain": data.get("domain"),
                "usage_type": data.get("usageType"),
                "last_reported_at": data.get(
                    "lastReportedAt"
                )
            }
        }

    except requests.RequestException as error:

        return {
            "ip_address": normalized_ip,
            "lookup_performed": False,
            "error": f"API request failed: {type(error).__name__}"
        }


if __name__ == "__main__":

    if len(sys.argv) != 2:
        print(
            "Usage: python3 abuseipdb_enrichment.py <IP>"
        )
        sys.exit(1)

    try:
        result = check_ip(sys.argv[1])

        print(json.dumps(result, indent=4))

    except (OSError, ValueError) as error:
        print(json.dumps({
            "error": str(error)
        }))
        sys.exit(1)
