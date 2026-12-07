# DotsonLab | SOC Automation Framework

![Status](https://img.shields.io/badge/Development-Active-green)
![Language](https://img.shields.io/badge/Language-Python%203-blue)
![SIEM](https://img.shields.io/badge/SIEM-Wazuh-orange)
![Framework](https://img.shields.io/badge/Framework-MITRE%20ATT%26CK-red)
![Intelligence](https://img.shields.io/badge/Intelligence-AbuseIPDB-purple)
![Category](https://img.shields.io/badge/Category-SOC%20Automation-green)
![Security](https://img.shields.io/badge/Security-Blue%20Team-blue)
![SOAR](https://img.shields.io/badge/SOAR-Foundational-orange)
![Platform](https://img.shields.io/badge/Platform-Linux-yellow)
![DFIR](https://img.shields.io/badge/DFIR-Incident%20Response-red)

## Project Overview

The DotsonLab SOC Automation Framework is a modular
Python-based defensive cybersecurity project designed
to extend the capabilities of a centralized Security
Information and Event Management (SIEM) environment.

The framework integrates Wazuh security alerts with
internal asset intelligence, MITRE ATT&CK classifications,
external threat intelligence, contextual risk scoring,
automated investigation recommendations, and structured
security incident management.

The project was developed within the DotsonLab
enterprise-style cybersecurity home laboratory.

This repository focuses on the software engineering,
Python development, security automation, and foundational
Security Orchestration, Automation, and Response (SOAR)
capabilities of the project.

## Project Objectives

- Automate security alert enrichment.
- Reduce repetitive manual SOC triage tasks.
- Integrate external threat intelligence.
- Identify internal assets and their criticality.
- Classify security detections using MITRE ATT&CK.
- Calculate contextual security risk scores.
- Generate automated investigation recommendations.
- Assign security incident priorities.
- Generate structured incident records.
- Maintain a centralized incident register.
- Support future automated incident response workflows.
- Develop reusable and maintainable Python modules.
- Implement automated software validation.

## Security Automation Architecture

```mermaid
flowchart TD
    A["Windows and Linux Security Telemetry"] --> B["Wazuh SIEM"]
    B --> C["Raw JSON Security Alerts"]
    C --> D["Python Alert Enrichment Engine"]

    D --> E["Asset Intelligence"]
    D --> F["MITRE ATT&CK Classification"]
    D --> G["AbuseIPDB Threat Intelligence"]

    E --> H["Contextual Risk Scoring"]
    F --> H
    G --> H

    H --> I["Risk Classification"]
    I --> J["Incident Prioritization"]
    J --> K["Investigation Recommendations"]
    K --> L["Enriched JSONL Records"]
    L --> M["Incident Management Framework"]

    M --> N["Incident JSON Records"]
    M --> O["CSV Incident Register"]

    N --> P["SOC Analyst Review"]
    O --> P

    P --> Q["Future Evidence Automation"]
    P --> R["Future Response Playbooks"]
```

This diagram represents the functional architecture
of the laboratory framework and planned extensions.

## Core Security Automation Modules

| Module | Responsibility | Publication Status |
|---|---|---|
| risk_scoring.py | Contextual risk assessment | Pending source review |
| soc_enrichment.py | Security alert enrichment | Pending source review |
| mitre_enrichment.py | MITRE ATT&CK classification | Pending source review |
| investigation_recommendations.py | Automated investigation guidance | Pending source review |
| incident_tracker.py | Centralized incident register maintenance | Pending source review |
| Asset Intelligence | Internal asset identification | Pending source review |
| AbuseIPDB Integration | External IP reputation intelligence | Pending source review |
| Evidence Integrity | Automated SHA-256 verification | Planned |
| Incident Correlation | Related alert identification | Planned |
| Response Playbooks | Controlled security response | Planned |

The original laboratory scripts will be reviewed,
sanitized, documented, and published incrementally.

## Security Automation Capabilities

### 1. Internal Asset Intelligence

Associates security events with internal assets
to provide additional investigation context.

Relevant asset attributes include:

- Hostname.
- Operating system.
- Asset role.
- Asset criticality.
- Laboratory environment.
- Source network address.

### 2. MITRE ATT&CK Enrichment

Associates custom security detections with
standardized adversary behavior classifications.

Validated laboratory classification:

| Attribute | Value |
|---|---|
| Detection Rule | 100101 |
| MITRE Technique | T1110 |
| Technique Name | Brute Force |
| Tactic | Credential Access |
| Detection Confidence | MEDIUM |

### 3. Threat Intelligence Integration

Integrates AbuseIPDB reputation intelligence
into the security investigation workflow.

Relevant capabilities include:

- IP reputation lookups.
- Abuse confidence score analysis.
- External threat context.
- Reputation-based risk adjustments.

Private network addresses require internal
asset context rather than public IP reputation
assessment alone.

### 4. Contextual Risk Scoring

Calculates security risk using multiple
investigative factors.

Relevant factors include:

- Native SIEM rule severity.
- Asset criticality.
- Detection confidence.
- Available threat intelligence.

#### Asset Criticality Weights

| Criticality | Points |
|---|---:|
| LOW | 10 |
| MEDIUM | 20 |
| HIGH | 35 |
| UNKNOWN | 15 |

#### Detection Confidence Weights

| Confidence | Points |
|---|---:|
| LOW | 5 |
| MEDIUM | 15 |
| HIGH | 25 |
| UNKNOWN | 0 |

These values represent the custom DotsonLab
risk-scoring methodology.

They are not official Wazuh or MITRE ATT&CK
severity standards.

### 5. Automated Alert Enrichment

Processes structured Wazuh security alerts
and incorporates additional investigative
context.

Enriched records are maintained in JSONL
format to support downstream analysis and
incident management.

### 6. Automated Investigation Recommendations

Provides structured investigation guidance
based on the detected security behavior.

Recommendations support analyst decision-making
rather than replacing human judgment.

### 7. Security Incident Management

Maintains structured incident records containing:

- Incident identifiers.
- Creation timestamps.
- Investigation status.
- Analyst assignment fields.
- Detection rule identifiers.
- Source IP information.
- Target account information.
- Contextual risk scores.
- Risk classifications.
- Incident priorities.

Individual incidents are maintained in JSON
format, while a centralized CSV register
supports incident tracking.

## Validated Laboratory Results

| Technical Measurement | Observed Result |
|---|---|
| Custom Detection Rule | 100101 |
| Native Rule Severity | 10 |
| MITRE ATT&CK Technique | T1110 |
| Asset Criticality | MEDIUM |
| Detection Confidence | MEDIUM |
| Baseline Risk Score | 60 |
| Baseline Risk Classification | HIGH |
| Elevated Reputation Test Score | 85 |
| Elevated Test Classification | CRITICAL |
| Reputation Risk Adjustment | +25 |
| Incident Priority | P2 |
| Registered Incidents | 1 |
| Incident Status | OPEN |
| Enriched Record Format | JSONL |
| Incident Record Format | JSON |
| Incident Register Format | CSV |

The elevated reputation result was generated
through controlled testing.

It does not represent a confirmed malicious
reputation finding for the internal workstation.

## Featured Security Incident

| Attribute | Observed Result |
|---|---|
| Incident ID | INC-20261123-8CF32ED1 |
| Detection Rule | 100101 |
| Source Asset | WIN11-01 |
| Target Account | siemtest |
| MITRE Technique | T1110 - Brute Force |
| Risk Score | 60 |
| Risk Classification | HIGH |
| Incident Priority | P2 |
| Incident Status | OPEN |
| Investigation Context | Authorized Laboratory Testing |

The incident demonstrates the integration of
security detection, alert enrichment, contextual
risk scoring, and structured incident registration.

No unauthorized compromise was established.

## Representative Enriched Alert

```json
{
  "rule_id": "100101",
  "source_asset": "WIN11-01",
  "source_ip": "REDACTED",
  "target_account": "siemtest",
  "asset_criticality": "MEDIUM",
  "mitre": {
    "technique_id": "T1110",
    "technique_name": "Brute Force",
    "tactic": "Credential Access",
    "confidence": "MEDIUM"
  },
  "risk_score": 60,
  "risk_level": "HIGH",
  "incident_priority": "P2"
}
```

This is a sanitized reconstruction of observed
laboratory values rather than an original
exported security record.

## Planned Repository Structure

```text
SOC-Automation/
├── README.md
├── .gitignore
├── .env.example
├── requirements.txt
├── scripts/
│   ├── risk_scoring.py
│   ├── soc_enrichment.py
│   ├── mitre_enrichment.py
│   ├── investigation_recommendations.py
│   └── incident_tracker.py
├── config/
├── examples/
├── tests/
├── documentation/
├── screenshots/
└── architecture/
```

The repository structure will be developed
incrementally as original source code and
supporting evidence are reviewed.

## Technologies and Tools

| Technology | Application |
|---|---|
| Python 3 | Security automation |
| Wazuh | Centralized SIEM |
| MITRE ATT&CK | Threat classification |
| AbuseIPDB | Threat intelligence |
| REST API | Intelligence integration |
| JSON | Structured security records |
| JSONL | Enriched security events |
| CSV | Incident tracking |
| Linux | Automation hosting |
| Bash | System administration |
| jq | Structured data analysis |
| SHA-256 | Evidence integrity |
| GitHub | Source control and documentation |

## Security and Privacy

The following controls guide public source
code publication:

- Remove API keys and authentication credentials.
- Sanitize internal network addresses.
- Exclude sensitive security logs.
- Use environment variables for secrets.
- Publish example configuration files.
- Validate security alert input.
- Protect incident investigation records.
- Distinguish original code from reconstructed examples.
- Require analyst approval for future containment actions.

## Development Roadmap

### Stage 1 - Repository Foundation

- [x] Establish repository.
- [x] Document project objectives.
- [ ] Configure security-focused .gitignore.
- [ ] Create environment configuration template.
- [ ] Document Python dependencies.

### Stage 2 - Source Code Publication

- [ ] Retrieve original Python modules.
- [ ] Review and sanitize source code.
- [ ] Publish asset enrichment module.
- [ ] Publish MITRE ATT&CK module.
- [ ] Publish AbuseIPDB integration.
- [ ] Publish risk-scoring engine.
- [ ] Publish investigation recommendations.
- [ ] Publish alert enrichment engine.
- [ ] Publish incident tracking module.

### Stage 3 - Testing and Validation

- [ ] Create sanitized sample security alerts.
- [ ] Develop automated unit tests.
- [ ] Validate risk-scoring behavior.
- [ ] Validate missing-field handling.
- [ ] Validate API error handling.
- [ ] Validate incident register generation.
- [ ] Implement automated regression testing.
- [ ] Configure GitHub Actions testing.

### Stage 4 - Advanced SOC Automation

- [ ] Implement continuous alert processing.
- [ ] Develop automated incident correlation.
- [ ] Implement alert deduplication.
- [ ] Develop dynamic asset identification.
- [ ] Implement threat intelligence caching.
- [ ] Automate SHA-256 evidence verification.
- [ ] Develop incident lifecycle management.
- [ ] Implement structured application logging.
- [ ] Develop analyst-approved response playbooks.

### Stage 5 - Advanced SOAR Integration

- [ ] Investigate TheHive integration.
- [ ] Investigate Shuffle SOAR integration.
- [ ] Investigate Microsoft Sentinel integration.
- [ ] Develop security automation dashboards.
- [ ] Develop incident notification workflows.
- [ ] Develop automated evidence packaging.
- [ ] Implement controlled response orchestration.

## Technical Skills Demonstrated

- Python programming
- Security automation
- SOC engineering
- SIEM integration
- REST API integration
- Cyber threat intelligence
- MITRE ATT&CK classification
- Detection engineering
- Contextual risk scoring
- Security alert enrichment
- Incident prioritization
- Incident management
- JSON and JSONL processing
- CSV data management
- Linux administration
- Security software development
- Foundational SOAR engineering

## Project Limitations

- Current validation focuses on an authorized
  authentication security scenario.
- Original source code publication remains pending.
- Continuous unattended processing requires verification.
- Enterprise-scale performance testing remains planned.
- Automated incident deduplication requires validation.
- Automated containment has not been implemented.
- Formal SOC performance metrics have not been established.

## Related Projects

### Enterprise SOC/SIEM Home Lab

The infrastructure and investigation environment
supporting this automation framework is documented
across 15 technical project phases.

[View SOC-SIEM-HomeLab](https://github.com/deangelodotson-droid/SOC-SIEM-HomeLab)

### Main Cybersecurity Portfolio

[View Cybersecurity Portfolio](https://github.com/deangelodotson-droid/Cybersecurity-Portfolio)

## Ethical Use

This project is intended for defensive cybersecurity,
authorized security testing, professional development,
and educational research.

All documented testing was conducted within an
authorized independent cybersecurity laboratory.

## About the Author

**De'Angelo Dotson**

Cybersecurity | Cyber Threat Hunting | SOC Engineering |
Security Automation | Digital Forensics | Network Engineering

[![LinkedIn](https://img.shields.io/badge/LinkedIn-DeAngelo%20Dotson-0077B5)](https://www.linkedin.com/in/deangelodotson/)

[![GitHub](https://img.shields.io/badge/GitHub-deangelodotson--droid-black)](https://github.com/deangelodotson-droid)

---

**DotsonLab SOC Automation Framework**

Defensive Cybersecurity | Intelligence-Driven Investigations |
Python Security Automation

**Development Status: Active**
