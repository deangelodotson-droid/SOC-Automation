# Phase 04 — Internal Asset Intelligence and IP Enrichment

![Status](https://img.shields.io/badge/Validation-Passed-success)
![Tests](https://img.shields.io/badge/Functional%20Tests-9%2F9-success)
![Language](https://img.shields.io/badge/Language-Python-blue)
![IPv4](https://img.shields.io/badge/IPv4-Supported-green)
![IPv6](https://img.shields.io/badge/IPv6-Supported-green)
![Category](https://img.shields.io/badge/Category-Asset%20Intelligence-purple)
![Environment](https://img.shields.io/badge/Environment-DotsonLab-black)

## Project Overview

Developed and validated a modular Python-based IP
enrichment component within the DotsonLab SOC
Automation Framework.

The module enhances security investigations by
validating IP addresses, normalizing network address
formats, classifying source addresses, identifying
known internal assets, and determining eligibility
for external IP reputation lookups.

The resulting asset intelligence provides contextual
information for downstream security alert enrichment,
risk assessment, and incident prioritization.

## Project Objectives

- Validate IPv4 and IPv6 addresses.
- Normalize IPv4-mapped IPv6 addresses.
- Classify network addresses.
- Identify known internal assets.
- Retrieve asset criticality information.
- Handle unknown assets.
- Determine public reputation lookup eligibility.
- Handle malformed IP address input.
- Generate structured JSON output.
- Support contextual SOC risk assessment.

## Source Code

| Component | Location |
|---|---|
| Python Module | [ip_enrichment.py](../scripts/ip_enrichment.py) |
| Example Inventory | [assets.example.json](../config/assets.example.json) |
| Local Inventory | config/assets.json |
| Runtime Environment | Python 3 |
| Laboratory Host | Wazuh Server |

The published Python module preserves the original
laboratory implementation.

The example asset inventory contains synthetic
network addresses and asset information.

## Python Dependencies

| Library | Function |
|---|---|
| ipaddress | IP validation and classification |
| json | Asset inventory and structured output |
| sys | Command-line argument processing |
| pathlib | Configuration path management |

All dependencies used directly by this module are
included in the Python standard library.

## Core Functions

| Function | Responsibility |
|---|---|
| load_assets() | Load the JSON asset inventory |
| enrich_ip(ip_string) | Validate, normalize, classify, and enrich an IP address |

## Module Architecture

```mermaid
flowchart TD
    A["Source IP Address"] --> B["IP Address Validation"]
    B --> C{"Valid Address?"}
    C -->|No| D["Structured JSON Error"]
    C -->|Yes| E["Address Normalization"]
    E --> F["IP Classification"]

    F --> G["PRIVATE"]
    F --> H["PUBLIC"]
    F --> I["LOOPBACK"]
    F --> J["RESERVED_OR_SPECIAL"]

    G --> K["Asset Inventory Lookup"]
    H --> K
    I --> K
    J --> K

    L["JSON Asset Inventory"] --> K

    K --> M{"Known Asset?"}
    M -->|Yes| N["Asset Metadata"]
    M -->|No| O["UNKNOWN"]

    N --> P["Structured JSON Output"]
    O --> P

    P --> Q["Risk Scoring Engine"]
    P --> R["Reputation Lookup Eligibility"]
```

## IP Address Classification

| Classification | Description |
|---|---|
| PRIVATE | Address classified as private by Python ipaddress |
| PUBLIC | Globally reachable address under the module's classification logic |
| LOOPBACK | Local host loopback address |
| RESERVED_OR_SPECIAL | Address not matching the preceding classifications |

Python's is_private property is broader than
RFC 1918 private IPv4 address space.

The classifications represent the original
module's implementation rather than a complete
network address taxonomy.

## Asset Inventory Schema

The asset inventory associates normalized IP
addresses with structured asset metadata.

```json
{
    "10.10.10.20": {
        "hostname": "LAB-WIN11-01",
        "role": "Domain-Joined Workstation",
        "operating_system": "Windows 11",
        "criticality": "MEDIUM",
        "environment": "SOC-HOMELAB"
    }
}
```

The above record is synthetic and does not
represent the actual laboratory network address.

## Asset Intelligence Attributes

| Attribute | Investigation Value |
|---|---|
| hostname | Identifies the associated endpoint |
| role | Provides operational context |
| operating_system | Supports platform-specific investigation |
| criticality | Supports contextual risk scoring |
| environment | Identifies the operational environment |

## Installation and Usage

From the repository root, create a local
asset inventory using the provided example.

```bash
cp config/assets.example.json config/assets.json
```

Run the IP enrichment module.

```bash
python3 scripts/ip_enrichment.py 10.10.10.20
```

The local asset inventory is excluded from
normal Git tracking through .gitignore.

Do not publish sensitive asset inventory data.

## Representative Enrichment Output

```json
{
    "original_ip": "10.10.10.20",
    "normalized_ip": "10.10.10.20",
    "classification": "PRIVATE",
    "known_asset": {
        "hostname": "LAB-WIN11-01",
        "role": "Domain-Joined Workstation",
        "operating_system": "Windows 11",
        "criticality": "MEDIUM",
        "environment": "SOC-HOMELAB"
    },
    "public_reputation_lookup": false
}
```

This example uses synthetic asset information
and the original module's output structure.

## IPv4-Mapped IPv6 Normalization

Windows security events may represent IPv4
addresses using IPv4-mapped IPv6 notation.

The module normalizes these addresses before
performing asset inventory lookups.

Example:

```text
::ffff:10.10.10.20
```

Normalized address:

```text
10.10.10.20
```

This functionality improves consistency when
correlating authentication events with internal
asset intelligence.

## Threat Intelligence Eligibility

The module determines whether an address
is eligible for public reputation lookup.

| Address Classification | Lookup Eligible |
|---|---|
| PUBLIC | True |
| PRIVATE | False |
| LOOPBACK | False |
| RESERVED_OR_SPECIAL | False |

This module does not directly perform external
API requests.

The eligibility flag provides context for
downstream threat intelligence processing.

## Functional Validation

Nine manual functional tests were performed
against the original Python module on the
DotsonLab Wazuh server.

### Test Results

| Test ID | Test Scenario | Observed Result | Status |
|---|---|---|---|
| TEST-001 | Known internal IPv4 asset | Asset metadata returned | PASS |
| TEST-002 | Unknown private IPv4 address | PRIVATE / UNKNOWN | PASS |
| TEST-003 | Public IPv4 address | PUBLIC | PASS |
| TEST-004 | IPv4 loopback address | LOOPBACK | PASS |
| TEST-005 | IPv4-mapped IPv6 address | Normalized to IPv4 | PASS |
| TEST-006 | Invalid IP address | Structured JSON error | PASS |
| TEST-007 | Native public IPv6 address | PUBLIC | PASS |
| TEST-008 | IPv6 loopback address | LOOPBACK | PASS |
| TEST-009 | Carrier-grade NAT shared address space | RESERVED_OR_SPECIAL | PASS |

### Validation Metrics

| Metric | Result |
|---|---|
| Total Functional Tests | 9 |
| Passed | 9 |
| Failed | 0 |
| Functional Test Pass Rate | 100% |
| IPv4 Processing | Validated |
| Native IPv6 Processing | Validated |
| IPv4-Mapped IPv6 Normalization | Validated |
| Known Asset Identification | Validated |
| Unknown Asset Handling | Validated |
| Invalid Input Handling | Validated |
| Reputation Lookup Eligibility | Validated |

The 100% pass rate applies to the nine manual
functional test scenarios performed.

It does not represent complete source code
coverage or comprehensive automated testing.

## Reproducible Test Commands

The following commands can be executed from
the repository root after configuring the
synthetic asset inventory.

```bash
# Known internal asset
python3 scripts/ip_enrichment.py 10.10.10.20

# Unknown private address
python3 scripts/ip_enrichment.py 10.255.255.250

# Public IPv4
python3 scripts/ip_enrichment.py 8.8.8.8

# IPv4 loopback
python3 scripts/ip_enrichment.py 127.0.0.1

# IPv4-mapped IPv6
python3 scripts/ip_enrichment.py ::ffff:10.10.10.20

# Invalid address
python3 scripts/ip_enrichment.py 999.999.999.999

# Native public IPv6
python3 scripts/ip_enrichment.py 2001:4860:4860::8888

# IPv6 loopback
python3 scripts/ip_enrichment.py ::1

# Carrier-grade NAT shared address space
python3 scripts/ip_enrichment.py 100.64.0.1
```

The known asset tests use synthetic addresses
instead of the original internal network address.

## Integration with SOC Automation

```mermaid
flowchart LR
    A["Wazuh Security Alert"] --> B["Source IP Extraction"]
    B --> C["ip_enrichment.py"]
    C --> D["Asset Context"]
    D --> E["risk_scoring.py"]
    E --> F["Contextual Risk Assessment"]
    F --> G["Incident Prioritization"]
    G --> H["SOC Investigation"]
```

The asset enrichment module supports downstream
risk assessment by providing asset criticality
and endpoint context.

The complete downstream workflow will be
reviewed in subsequent development phases.

## Security Considerations

- Internal asset information is maintained
  separately from Python source code.
- No hardcoded API credentials were identified
  in the reviewed module.
- Public examples use synthetic asset information.
- Local asset inventories are excluded from Git.
- Invalid IP addresses return structured errors.
- Reputation lookup eligibility is restricted
  to addresses classified as PUBLIC.
- The module performs local processing without
  directly contacting external intelligence services.

## Technical Accomplishments

- Developed a modular Python IP enrichment component.
- Implemented IPv4 and IPv6 address validation.
- Implemented IPv4-mapped IPv6 normalization.
- Implemented network address classification.
- Integrated JSON-based internal asset intelligence.
- Retrieved contextual asset criticality information.
- Implemented unknown asset handling.
- Implemented malformed IP address handling.
- Generated structured JSON security output.
- Validated nine functional test scenarios.
- Achieved a 100% pass rate across the tested scenarios.
- Established reusable asset context for SOC automation.

## Known Limitations

- Asset identification relies on a static JSON inventory.
- Dynamic DHCP and DNS correlation are not implemented.
- Asset inventory schema validation is not implemented.
- Malformed inventory JSON may be incorrectly reported
  as an invalid IP address because JSONDecodeError
  inherits from ValueError.
- Inventory loading errors require more consistent
  handling when the module is imported.
- The address classification logic does not distinguish
  every special-purpose network address category.
- Invalid IP input returns a JSON error but does not
  explicitly set a nonzero command-line exit status.
- Automated unit testing remains a future milestone.
- Performance testing has not been performed.

## Future Development

- [ ] Add Python type hints.
- [ ] Add function docstrings.
- [ ] Implement asset inventory schema validation.
- [ ] Improve exception handling.
- [ ] Implement consistent CLI exit codes.
- [ ] Implement dynamic asset discovery.
- [ ] Integrate DHCP and DNS asset correlation.
- [ ] Develop automated Python unit tests.
- [ ] Implement structured application logging.
- [ ] Integrate configurable asset inventory paths.
- [ ] Expand special-purpose address test coverage.

## Supporting Evidence

Functional testing was performed on the original
DotsonLab Wazuh server.

Supporting terminal screenshots demonstrate:

- Known asset identification.
- Unknown private address classification.
- Public IPv4 classification.
- IPv4 loopback classification.
- IPv4-mapped IPv6 normalization.
- Invalid IP address handling.
- Native IPv6 classification.
- IPv6 loopback classification.
- Shared address space classification.

Original screenshots require sanitization before
public release.

## Skills Demonstrated

- Python security automation
- Network engineering
- IPv4 and IPv6 addressing
- Asset intelligence
- Network address normalization
- JSON configuration management
- Security input validation
- Contextual risk assessment
- SOC alert enrichment
- Functional software testing
- Defensive cybersecurity engineering

## Final Outcome

Successfully validated the original DotsonLab
IP enrichment module across nine functional
test scenarios.

The module provides a reusable foundation
for internal asset identification, security
alert enrichment, contextual risk scoring,
and threat intelligence eligibility assessment.

## References

- Python ipaddress Documentation:
  https://docs.python.org/3/library/ipaddress.html

- Python JSON Documentation:
  https://docs.python.org/3/library/json.html

- RFC 1918 - Address Allocation for Private Internets:
  https://www.rfc-editor.org/rfc/rfc1918

- RFC 6598 - Shared Address Space:
  https://www.rfc-editor.org/rfc/rfc6598

---

**Author:** De'Angelo Dotson

**Project:** DotsonLab SOC Automation Framework

**Phase:** 04 - Internal Asset Intelligence

**Functional Validation:** 9/9 Passed

**Development Status:** Validated - Improvements Planned
