# Security Policy

## DotsonLab SOC Automation Framework

The DotsonLab SOC Automation Framework is an
independent defensive cybersecurity and security
automation project.

Security, privacy, evidence integrity, and responsible
development are fundamental project objectives.

## Supported Versions

| Version | Support Status |
|---|---|
| Development Branch | Active Development |
| Production Releases | Not Yet Available |

This project is currently intended for authorized
laboratory and educational use.

## Secrets Management

Sensitive authentication information must never
be committed to this repository.

Protected information includes:

- API keys.
- Authentication credentials.
- Access tokens.
- Private encryption keys.
- Wazuh API credentials.
- Internal network configurations.
- Sensitive asset inventory records.
- Confidential investigation information.

Environment variables should be used for
application secrets.

The `.env.example` file provides a sanitized
configuration reference.

Actual `.env` files must remain outside
public source control.

## Security Data Protection

The following information must be reviewed
and sanitized before public release:

- Security alert records.
- Authentication event logs.
- Internal IP addresses.
- Incident investigation records.
- Asset inventory information.
- Network packet captures.
- Digital forensic evidence.
- System configuration files.
- Security monitoring screenshots.

Original forensic evidence should remain
in authorized storage.

Publicly released examples should be clearly
identified as sanitized or synthetic records.

## Secure Development Principles

The project follows these development objectives:

- Input validation.
- Least privilege.
- Secure configuration management.
- Appropriate exception handling.
- Dependency management.
- Credential protection.
- TLS certificate verification.
- Structured application logging.
- Automated software testing.
- Evidence integrity verification.
- Analyst oversight.
- Responsible disclosure.

These objectives guide ongoing development.

Not all controls have been implemented or
independently validated.

## Automated Response Safety

Automated security response capabilities
must be designed with appropriate safeguards.

Proposed safeguards include:

- Analyst approval.
- Explicit authorization.
- Action logging.
- Defined response boundaries.
- Recovery procedures.
- Controlled laboratory testing.

Automated containment and remediation are
not currently implemented.

## Reporting a Vulnerability

If a potential security vulnerability is
identified within this repository, please
report it responsibly.

Use GitHub private vulnerability reporting
when available.

Alternatively, contact the repository owner
through the professional LinkedIn profile:

https://www.linkedin.com/in/deangelodotson/

Please include:

- A description of the vulnerability.
- The affected file or module.
- Steps to reproduce the issue safely.
- Potential security impact.
- Suggested remediation, if available.

Do not publish sensitive credentials,
private investigation data, or confidential
security findings in public GitHub issues.

## Responsible Use

This project is intended for:

- Defensive cybersecurity.
- Authorized security testing.
- Security operations research.
- Educational laboratory environments.
- Professional development.
- Security automation engineering.

Unauthorized use against third-party systems
is outside the intended scope of this project.

## Project Maintainer

De'Angelo Dotson

DotsonLab SOC Automation Framework

GitHub: https://github.com/deangelodotson-droid

---

Security is an ongoing development responsibility.
