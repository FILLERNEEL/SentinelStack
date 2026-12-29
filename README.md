# SentinelStack

<p align="center">
  <strong>Website Security Monitoring & Configuration Analysis</strong>
  <br>
  An open-source Python project for monitoring essential website security configurations.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Status-Development-orange" alt="Project Status">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="License">
</p>

---

## Overview

**SentinelStack** is a modular, Python-based website security monitoring tool designed to inspect essential website configurations and track changes across multiple scans.

It performs website availability checks, DNS resolution, SSL certificate inspection, and HTTP security header analysis. Scan results are stored locally in JSON format, allowing users to review historical results and compare changes over time.

The project is being developed as a foundation for a more comprehensive website security monitoring platform.

## Features

| Module | Description |
|---|---|
| Website Monitoring | Checks HTTPS availability and records HTTP response status. |
| DNS Analysis | Resolves domain names to IPv4 addresses. |
| SSL Monitoring | Checks certificate validity and expiration information. |
| Security Headers | Checks for HSTS, CSP, X-Content-Type-Options and X-Frame-Options. |
| Scan History | Displays previously generated scan reports. |
| Scan Comparison | Identifies changes between two scans of a domain. |
| JSON Reporting | Stores structured scan results for later analysis. |

## Architecture

SentinelStack uses a modular architecture in which each scanner component handles a specific task.

```text
                 USER INPUT
                     |
                     v
              StackScanner.py
                     |
          +----------+----------+
          |          |          |
          v          v          v
       Website      DNS         SSL
       Checker    Checker     Checker
          |          |          |
          +----------+----------+
                     |
                     v
               Headers Checker
                     |
                     v
              Central Report
                     |
                     v
                JSON Storage
                     |
              +------+------+
              |             |
              v             v
          Scan History  Scan Comparison
```

## Project Structure

```text
SentinelStack/
│
├── StackScanner.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── scanner/
│   ├── __init__.py
│   ├── website.py
│   ├── dns.py
│   ├── ssl_checker.py
│   ├── headers.py
│   ├── history.py
│   └── compare.py
│
├── reports/
└── tests/
```

## Getting Started

### Prerequisites

- Python 3.x
- pip
- Internet connection

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/FILLERNEEL/SentinelStack.git
```

**2. Navigate to the project directory**

```bash
cd SentinelStack
```

**3. Install dependencies**

```bash
python -m pip install -r requirements.txt
```

**4. Start the application**

```bash
python StackScanner.py
```

## Usage

After launching SentinelStack, the interactive command-line interface provides the following options:

```text
=============================================
       SENTINELSTACK SECURITY SCANNER
=============================================

1. Scan a website
2. View scan history
3. Compare two scans
4. Exit
```

Enter a domain when prompted to perform a scan. Results are displayed in the terminal and saved as a JSON report inside the `reports/` directory.

## Technology Stack

- **Python** — Application logic and scanner modules
- **Requests** — HTTP/HTTPS communication
- **Socket** — DNS resolution
- **SSL** — Certificate inspection
- **JSON** — Structured report storage
- **Git & GitHub** — Version control

## Current Limitations

SentinelStack is an evolving educational project. Its current implementation has the following limitations:

- DNS checks currently support IPv4 resolution.
- Security header checks focus on header presence rather than policy quality.
- Website availability checks do not classify HTTP error responses as separate security findings.
- Scans are initiated manually.
- Reports are stored locally rather than in a database.
- The project does not perform penetration testing or active vulnerability exploitation.

## Roadmap

Planned improvements:

- [ ] Automated unit and integration tests using Pytest
- [ ] Improved security header policy evaluation
- [ ] Scheduled monitoring
- [ ] Multi-domain monitoring
- [ ] SSL expiration alerts
- [ ] Database-backed scan history
- [ ] Web-based monitoring dashboard
- [ ] More detailed security reports and risk scoring

## Responsible Use

SentinelStack is intended for authorized website monitoring and educational purposes.

Only scan domains that you own or have explicit permission to assess. The tool is not a replacement for a professional security audit or comprehensive vulnerability assessment.

## Author

**Neeladitya Dhar**

BCA Cybersecurity Student | Python Developer

- GitHub: [FILLERNEEL](https://github.com/FILLERNEEL)
- Repository: [SentinelStack](https://github.com/FILLERNEEL/SentinelStack)

---

<p align="center">
  <sub>Built to learn, experiment, and improve website security monitoring.</sub>
</p>