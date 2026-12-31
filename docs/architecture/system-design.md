# SentinelStack - System Design

## 1. Project Overview

SentinelStack is an open-source website security monitoring platform designed to assess publicly observable website security configurations.

Users will be able to register websites, run security checks, review scan results, compare historical scans, and monitor security configuration changes.

The initial implementation will focus on defensive security monitoring rather than exploitation or penetration testing.

## 2. Project Objectives

- Monitor website availability.
- Resolve domain DNS records.
- Inspect SSL/TLS certificates and expiration dates.
- Evaluate HTTP security headers.
- Store scan results and historical records.
- Compare results between scans.
- Provide a dashboard for viewing security status.
- Support scheduled monitoring and notifications in future releases.

## 3. High-Level Architecture

The system consists of three primary layers:

### Frontend

Responsible for the user interface, dashboard, website management, scan results, historical reports, and visualizations.

### Backend

Responsible for API endpoints, authentication, scan orchestration, business logic, data validation, and database communication.

### Scanning Engine

Responsible for website availability, DNS, SSL/TLS, and HTTP security-header checks.

The scanning engine will operate as a separate module integrated into the backend.

## 4. Component Responsibilities

| Component | Responsibility |
|---|---|
| API | Handles frontend requests and responses |
| Core | Application configuration and security |
| Scanners | Performs technical security checks |
| Services | Coordinates application operations |
| Models | Defines database entities |
| Schemas | Validates request and response data |
| Database | Manages persistent storage |
| Tests | Verifies application behaviour |
| Frontend | Displays information and accepts user input |

## 5. Scan Workflow

1. A user submits a website through the frontend.
2. The backend validates the submitted domain.
3. The scan service initiates the scanning process.
4. The scanning engine performs configured checks.
5. Results are collected and normalized.
6. The backend stores the scan results.
7. The API returns the results to the frontend.
8. The frontend displays the scan report.

## 6. Initial Scanning Modules

- Website availability checker
- DNS resolver
- SSL/TLS certificate checker
- HTTP security-header analyzer

Future modules will be introduced after their requirements and tests are defined.

## 7. Planned Technology Stack

| Layer | Technology |
|---|---|
| Backend language | Python |
| Backend API | FastAPI |
| Frontend | React |
| Frontend language | TypeScript |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Testing | Pytest |
| Version control | Git and GitHub |

## 8. Security Principles

- Only scan websites the user owns or has explicit authorization to assess.
- Validate and normalize user-submitted domains.
- Prevent server-side request forgery (SSRF).
- Apply request timeouts and resource limits.
- Never expose credentials or secret configuration values.
- Validate all API inputs.
- Store passwords securely if authentication is implemented.
- Keep dependencies updated.
- Log errors without exposing sensitive information.

## 9. Development Phases

### Phase 1 - Architecture and Project Foundation

- Define repository structure.
- Document system architecture.
- Establish development standards.
- Define module responsibilities.

### Phase 2 - Backend

- Set up the Python backend.
- Integrate existing scanning modules.
- Build API endpoints.
- Implement database integration.
- Add automated tests.
- Implement authentication and security controls.

### Phase 3 - Frontend

- Set up the React application.
- Build the dashboard.
- Implement website management.
- Display scan reports and history.
- Add scan comparison views.

### Phase 4 - Advanced Features

- Scheduled scans.
- Change detection.
- Notifications.
- Improved security analysis.
- Deployment and monitoring.

## 10. Current Project Status

The project currently has a working command-line scanner with basic website availability, DNS, SSL/TLS, HTTP security-header checks, JSON reports, scan history, and scan comparison.

The backend API, database, authentication, and frontend have not yet been implemented.

This document describes the intended architecture, not completed functionality.

---

**Project:** SentinelStack

**Repository:** FILLERNEEL/SentinelStack

**Status:** Architecture and foundation development
