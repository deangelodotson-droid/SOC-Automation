# Phase 05 — MITRE ATT&CK Threat Intelligence Enrichment

![Status](https://img.shields.io/badge/Validation-Passed-success)
![Tests](https://img.shields.io/badge/Functional%20Tests-7%2F7-success)
![Language](https://img.shields.io/badge/Language-Python-blue)
![Framework](https://img.shields.io/badge/Framework-MITRE%20ATT%26CK-red)
![SIEM](https://img.shields.io/badge/SIEM-Wazuh-orange)
![Technique](https://img.shields.io/badge/Technique-T1110-red)
![Category](https://img.shields.io/badge/Category-Detection%20Engineering-purple)
![Environment](https://img.shields.io/badge/Environment-DotsonLab-black)

## Project Overview

Developed and validated a modular Python-based MITRE
ATT&CK enrichment component within the DotsonLab SOC
Automation Framework.

The module associates Wazuh detection rule identifiers
with standardized adversary behavior classifications,
contextual detection confidence, and structured
security investigation recommendations.

The resulting threat intelligence supports contextual
risk scoring, security alert enrichment, incident
prioritization, and SOC analyst decision-making.

## Project Objectives

- Integrate Wazuh detection rules with MITRE ATT&CK.
- Automate threat technique classification.
- Identify associated adversary tactics.
- Establish contextual detection confidence levels.
- Generate structured investigation context.
- Handle unknown detection rule identifiers.
- Normalize incoming rule identifiers.
- Maintain a configurable detection intelligence database.
- Generate structured JSON output.
- Support downstream SOC automation.

## Source Code

| Component | Location |
|---|---|
| Python Module | [mitre_enrichment.py](../scripts/mitre_enrichment.py) |
| Detection Configuration | [mitre_mapping.json](../config/mitre_mapping.json) |
| Runtime | Python 3 |
| SIEM Platform | Wazuh |
| Threat Framework | MITRE ATT&CK |

The published module preserves the original laboratory
implementation.

## Python Dependencies

| Library | Function |
|---|---|
| json | Configuration loading and structured output |
| sys | Command-line argument processing |
| pathlib | Configuration path management |

All direct dependencies are included in the Python
standard library.

## Core Functions

| Function | Responsibility |
|---|---|
| load_mitre_mapping() | Load the detection intelligence configuration |
| enrich_rule(rule_id) | Normalize and enrich a detection rule identifier |

## Module Architecture

```mermaid
flowchart TD
    A["Wazuh Security Alert"] --> B["Detection Rule ID"]
    B --> C["Rule ID Normalization"]
    C --> D["MITRE Enrichment Engine"]
    E["MITRE Mapping Configuration"] --> D

    D --> F{"Mapping Found?"}

    F -->|Yes| G["MITRE ATT&CK Technique"]
    F -->|No| H["UNKNOWN Mapping"]

    G --> I["Threat Tactic"]
    G --> J["Detection Confidence"]
    G --> K["Investigation Recommendations"]

    I --> L["Structured JSON Output"]
    J --> L
    K --> L
    H --> L

    L --> M["Contextual Risk Scoring"]
    L --> N["SOC Alert Enrichment"]
    M --> O["Incident Prioritization"]
    N --> O
    O --> P["SOC Analyst Investigation"]
```

## MITRE ATT&CK Detection Intelligence

### Technique Classification

| Attribute | Value |
|---|---|
| Technique ID | T1110 |
| Technique Name | Brute Force |
| Tactic ID | TA0006 |
| Tactic Name | Credential Access |
| Detection Platform | Wazuh |
| Authentication Protocol | Kerberos |
| Monitored Environment | Active Directory |

TA0006 is the standard MITRE ATT&CK tactic identifier.
The original module returns the tactic name rather
than a separate tactic ID field.

## Configured Detection Rules

| Rule ID | Detection Scenario | Technique | Confidence |
|---|---|---|---|
| 100100 | Isolated Kerberos authentication failure | T1110 | LOW |
| 100101 | Correlated Kerberos authentication failures | T1110 | MEDIUM |

The confidence values represent custom DotsonLab
detection assessments rather than official MITRE
ATT&CK confidence ratings.

## Rule 100100 — Isolated Authentication Failure

An isolated Kerberos authentication failure may
result from an incorrect password or another
authentication problem.

A single failure does not independently establish
malicious brute-force activity.

### Detection Attributes

| Attribute | Value |
|---|---|
| Rule ID | 100100 |
| MITRE Technique | T1110 |
| Tactic | Credential Access |
| Confidence | LOW |
| Investigation Recommendations | 4 |

### Investigation Recommendations

1. Identify the affected Active Directory account.
2. Determine the source IP address.
3. Check for additional authentication failures.
4. Review account lockout events.

## Rule 100101 — Correlated Authentication Failures

Multiple failed Kerberos authentication attempts
against the same account within a documented
60-second correlation window may indicate password
guessing or an authentication configuration problem.

### Detection Attributes

| Attribute | Value |
|---|---|
| Rule ID | 100101 |
| MITRE Technique | T1110 |
| Tactic | Credential Access |
| Confidence | MEDIUM |
| Documented Correlation Window | 60 seconds |
| Investigation Recommendations | 6 |

### Investigation Recommendations

1. Identify the source workstation.
2. Review authentication failures for the affected account.
3. Check Windows Event ID 4740 for account lockouts.
4. Investigate whether successful authentication followed the failures.
5. Determine whether the activity was authorized testing.
6. Escalate suspicious activity according to the incident response procedure.

The enrichment module retrieves the configured
correlation description. It does not independently
correlate Windows authentication events.

## Contextual Detection Confidence

```mermaid
flowchart TD
    A["Kerberos Authentication Alert"] --> B{"Detection Rule"}

    B --> C["100100"]
    B --> D["100101"]
    B --> E["Unmapped Rule"]

    C --> F["Isolated Failure"]
    D --> G["Correlated Failures"]

    F --> H["LOW Confidence"]
    G --> I["MEDIUM Confidence"]
    E --> J["UNKNOWN Mapping"]

    H --> K["4 Investigation Recommendations"]
    I --> L["6 Investigation Recommendations"]

    K --> M["Contextual Risk Assessment"]
    L --> M
    J --> N["Additional Classification Required"]

    M --> O["SOC Analyst Review"]
    N --> O
```

This approach provides differentiated investigation
context without automatically treating every failed
authentication attempt as a confirmed attack.

## Configuration Schema

The detection intelligence configuration associates
rule identifiers with structured MITRE ATT&CK metadata.

| Configuration Field | Purpose |
|---|---|
| technique_id | Standardized technique identifier |
| technique_name | Human-readable technique name |
| tactic | Associated adversary tactic |
| description | Contextual detection explanation |
| confidence | Local detection confidence |
| investigation_steps | Structured analyst recommendations |

Additional detection mappings can be introduced
without modifying the Python enrichment engine.

## Installation and Usage

From the repository root, execute the module
with a configured Wazuh rule identifier.

```bash
python3 scripts/mitre_enrichment.py 100100
```

For correlated authentication failures:

```bash
python3 scripts/mitre_enrichment.py 100101
```

The module loads its configuration from:

```text
config/mitre_mapping.json
```

## Representative Enrichment Output

```json
{
    "rule_id": "100101",
    "mitre_attack": {
        "technique_id": "T1110",
        "technique_name": "Brute Force",
        "tactic": "Credential Access",
        "confidence": "MEDIUM"
    }
}
```

This is an abbreviated representation of the
validated output.

The complete response also includes the detection
description and investigation recommendations.

## Unknown Detection Rule Handling

Detection rules without a configured MITRE mapping
return a structured response.

```json
{
    "rule_id": "999999",
    "mitre_mapping": "UNKNOWN",
    "message": "No MITRE ATT&CK mapping configured"
}
```

An unknown mapping does not indicate that an alert
is harmless. It indicates that additional threat
classification may be required.

## Programmatic Integration

The module can be imported by other Python
security automation components.

```python
from mitre_enrichment import enrich_rule

result = enrich_rule(100101)

print(result)
```

Integer rule identifiers are normalized to strings
before performing configuration lookups.

This supports integration with the contextual
risk-scoring engine.

## Functional Validation

Seven manual functional test scenarios were
executed on the original DotsonLab Wazuh server.

The investigation recommendation test included
two separate count validations.

### Test Results

| Test ID | Test Scenario | Observed Result | Status |
|---|---|---|---|
| TEST-001 | Isolated authentication failure | T1110 / LOW | PASS |
| TEST-002 | Correlated authentication failures | T1110 / MEDIUM | PASS |
| TEST-003 | Unknown detection rule | UNKNOWN | PASS |
| TEST-004 | Missing CLI argument | Usage message / Exit code 1 | PASS |
| TEST-005 | Integer rule ID normalization | Successful conversion | PASS |
| TEST-006 | Configuration JSON validation | Valid JSON | PASS |
| TEST-007A | Correlated investigation steps | 6 recommendations | PASS |
| TEST-007B | Isolated investigation steps | 4 recommendations | PASS |

### Validation Metrics

| Metric | Result |
|---|---|
| Functional Test Scenarios | 7 |
| Passed | 7 |
| Failed | 0 |
| Functional Test Pass Rate | 100% |
| Configured Detection Rules | 2 |
| MITRE ATT&CK Techniques | 1 |
| Investigation Recommendations | 10 |
| Unknown Rule Handling | Validated |
| Rule ID Normalization | Validated |
| Configuration Syntax | Validated |
| CLI Argument Handling | Validated |

The 100% pass rate applies only to the executed
manual functional test scenarios.

It does not represent complete source code coverage.

## Reproducible Test Commands

Execute the following commands from the
repository root.

```bash
# Isolated authentication failure
python3 scripts/mitre_enrichment.py 100100

# Correlated authentication failures
python3 scripts/mitre_enrichment.py 100101

# Unknown detection rule
python3 scripts/mitre_enrichment.py 999999

# Missing command-line argument
python3 scripts/mitre_enrichment.py
echo $?

# Integer rule identifier normalization
PYTHONPATH=scripts python3 -c 'from mitre_enrichment import enrich_rule; import json; print(json.dumps(enrich_rule(100101), indent=4))'

# Validate configuration syntax
jq empty config/mitre_mapping.json

# Validate correlated investigation recommendation count
python3 scripts/mitre_enrichment.py 100101 | jq '.mitre_attack.investigation_steps | length'

# Validate isolated investigation recommendation count
python3 scripts/mitre_enrichment.py 100100 | jq '.mitre_attack.investigation_steps | length'
```

### Observed Recommendation Counts

```text
Rule 100101: 6
Rule 100100: 4
```

## Integration with Contextual Risk Scoring

```mermaid
flowchart LR
    A["Wazuh Alert"] --> B["Detection Rule ID"]
    A --> C["Source IP Address"]

    B --> D["MITRE Enrichment"]
    C --> E["IP Enrichment"]

    D --> F["Detection Confidence"]
    E --> G["Asset Criticality"]

    F --> H["Risk Scoring Engine"]
    G --> H

    H --> I["Risk Classification"]
    I --> J["Incident Prioritization"]
    J --> K["SOC Investigation"]
```

The MITRE enrichment and IP enrichment modules
provide complementary investigative context for
the downstream risk-scoring engine.

The complete risk calculation will be reviewed
during subsequent development phases.

## Security Considerations

- Detection intelligence is separated from application logic.
- No hardcoded credentials were identified in the reviewed module.
- Unknown detection rules return structured responses.
- Detection confidence supports contextual investigation.
- MITRE mappings describe potentially relevant adversary behavior.
- Technique classification does not independently establish compromise.
- Investigation recommendations support human analyst oversight.
- Configuration files should be reviewed before modification.

## Technical Accomplishments

- Developed a modular Python MITRE ATT&CK enrichment engine.
- Integrated two custom Wazuh detection rule mappings.
- Implemented standardized T1110 threat classification.
- Established contextual LOW and MEDIUM confidence levels.
- Implemented ten structured SOC investigation recommendations.
- Implemented detection rule identifier normalization.
- Implemented unknown rule handling.
- Implemented command-line argument validation.
- Established a configurable detection intelligence knowledge base.
- Successfully validated seven manual functional test scenarios.
- Established reusable threat context for automated risk assessment.

## Known Limitations

- Only two detection rules are currently configured.
- Both detection rules map to the same MITRE technique.
- MITRE mapping configuration is maintained manually.
- Configuration schema validation is not implemented.
- Configuration is loaded for each enrichment operation.
- Known and unknown rules return different output field names.
- Imported function calls require downstream error handling.
- MITRE ATT&CK framework version tracking is not implemented.
- Automated unit testing remains planned.
- Underlying Wazuh event correlation is outside this module.
- Enterprise-scale performance has not been evaluated.

## Future Detection Engineering Opportunities

| Technique ID | Technique Name | Potential Monitoring Scenario |
|---|---|---|
| T1078 | Valid Accounts | Suspicious account authentication |
| T1059.001 | PowerShell | Suspicious PowerShell execution |
| T1003 | OS Credential Dumping | Credential access activity |
| T1053.005 | Scheduled Task | Suspicious task creation |
| T1136 | Create Account | Unauthorized account creation |
| T1543.003 | Windows Service | Suspicious service creation |
| T1021.001 | Remote Desktop Protocol | Suspicious remote access |
| T1070.001 | Clear Windows Event Logs | Security log tampering |
| T1046 | Network Service Discovery | Internal network scanning |
| T1105 | Ingress Tool Transfer | Suspicious file transfers |
| T1486 | Data Encrypted for Impact | Potential ransomware activity |

These mappings represent proposed future development
opportunities and have not yet been implemented
or validated.

## Future Development

- [ ] Expand MITRE ATT&CK detection mappings.
- [ ] Implement configuration schema validation.
- [ ] Add Python type hints and docstrings.
- [ ] Standardize enrichment output schemas.
- [ ] Implement configuration caching.
- [ ] Implement ATT&CK framework version tracking.
- [ ] Develop automated unit tests.
- [ ] Implement structured application logging.
- [ ] Support configurable mapping file locations.
- [ ] Expand detection engineering coverage.

## Supporting Evidence

Manual terminal validation confirmed:

- Successful isolated authentication failure enrichment.
- Successful correlated authentication failure enrichment.
- Correct unknown detection rule handling.
- Correct command-line argument validation.
- Successful integer rule identifier normalization.
- Valid JSON configuration syntax.
- Six correlated authentication investigation recommendations.
- Four isolated authentication investigation recommendations.

Original terminal evidence requires review and
sanitization before public release.

## Skills Demonstrated

- Python security automation
- MITRE ATT&CK
- Detection engineering
- Cyber threat intelligence
- Kerberos authentication analysis
- Active Directory security monitoring
- SIEM alert enrichment
- SOC investigation methodology
- JSON configuration management
- Contextual risk assessment
- Modular software engineering
- Functional software testing

## Final Outcome

Successfully developed and validated a reusable
MITRE ATT&CK enrichment component supporting
intelligence-driven security investigations.

The module establishes a foundation for contextual
risk scoring, automated alert enrichment, incident
prioritization, and future detection engineering
expansion.

## References

- MITRE ATT&CK:
  https://attack.mitre.org/

- T1110 - Brute Force:
  https://attack.mitre.org/techniques/T1110/

- TA0006 - Credential Access:
  https://attack.mitre.org/tactics/TA0006/

- Wazuh Documentation:
  https://documentation.wazuh.com/

- Python JSON Documentation:
  https://docs.python.org/3/library/json.html

---

**Author:** De'Angelo Dotson

**Project:** DotsonLab SOC Automation Framework

**Phase:** 05 - MITRE ATT&CK Enrichment

**Functional Validation:** 7/7 Passed

**Development Status:** Validated - Expansion Planned
