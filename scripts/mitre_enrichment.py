#!/usr/bin/env python3

import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MITRE_FILE = BASE_DIR / "config" / "mitre_mapping.json"


def load_mitre_mapping():
    with open(MITRE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def enrich_rule(rule_id):
    mappings = load_mitre_mapping()

    rule_id = str(rule_id)

    mapping = mappings.get(rule_id)

    if mapping is None:
        return {
            "rule_id": rule_id,
            "mitre_mapping": "UNKNOWN",
            "message": "No MITRE ATT&CK mapping configured"
        }

    return {
        "rule_id": rule_id,
        "mitre_attack": mapping
    }


if __name__ == "__main__":

    if len(sys.argv) != 2:
        print("Usage: python3 mitre_enrichment.py <RULE_ID>")
        sys.exit(1)

    try:
        result = enrich_rule(sys.argv[1])
        print(json.dumps(result, indent=4))

    except (OSError, json.JSONDecodeError) as error:
        print(json.dumps({
            "error": f"MITRE mapping unavailable: {error}"
        }))
        sys.exit(1)
