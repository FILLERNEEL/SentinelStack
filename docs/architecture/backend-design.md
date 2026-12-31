# SentinelStack - Backend Architecture

## 1. Purpose

The backend handles application logic, API communication, scan execution, data validation, database operations, and security.

Planned framework: Python with FastAPI.

## 2. Architecture Layers

1. API - handles HTTP requests and responses.
2. Core - manages configuration, logging, and security.
3. Services - coordinates application operations.
4. Scanners - performs technical website checks.
5. Models - defines database entities.
6. Schemas - validates API data.
7. Database - manages persistent storage.

## 3. Directory Structure

```text
backend/
    app/
        api/
            v1/
        core/
        scanners/
        services/
        models/
        schemas/
        database/
        main.py
    tests/
        unit/
        integration/
    requirements.txt
```

## 4. Planned API Endpoints

Base path: /api/v1

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Backend health check |
| POST | /scans | Start a website scan |
| GET | /scans/{scan_id} | Retrieve scan details |
| GET | /websites | List registered websites |
| POST | /websites | Register a website |
| GET | /websites/{website_id} | Retrieve website details |
| GET | /websites/{website_id}/scans | Retrieve scan history |

These endpoints are planned, not implemented.

## 5. Scan Lifecycle

A scan will use four states:

- queued
- running
- completed
- failed

Each scan will record its identifier, website, status, timestamps, results, and error information when applicable.

## 6. Database Entities

### User
- id
- email
- password_hash
- created_at

### Website
- id
- user_id
- domain
- created_at

### Scan
- id
- website_id
- status
- started_at
- completed_at
- results

A user can own multiple websites. A website can have multiple scan records.

## 7. Existing Scanner Integration

| Existing File | Planned Destination |
|---|---|
| scanner/website.py | backend/app/scanners/website.py |
| scanner/dns.py | backend/app/scanners/dns.py |
| scanner/ssl_checker.py | backend/app/scanners/ssl_checker.py |
| scanner/headers.py | backend/app/scanners/headers.py |

Existing modules will be reviewed and tested before migration.

## 8. Security Requirements

- Validate and normalize domain names.
- Block loopback, private, link-local, and restricted IP addresses.
- Revalidate DNS resolution results.
- Prevent DNS rebinding and redirect-based SSRF bypasses.
- Apply connection timeouts and scan limits.
- Protect application secrets.
- Implement authentication and authorization.
- Avoid exposing internal errors through API responses.

## 9. Testing Strategy

### Unit Tests
Test scanners, validators, services, and utilities independently.

### Integration Tests
Test API endpoints, database operations, and complete scan workflows.

### Security Tests
Test invalid domains, private IP rejection, redirects, and SSRF protections.

External network requests should be mocked where practical.

## 10. Implementation Order

1. Backend application setup.
2. Configuration and logging.
3. Scanner review and migration.
4. Domain validation and SSRF protection.
5. Scan service.
6. API endpoints.
7. Database integration.
8. Automated testing.
9. Authentication and authorization.
10. API documentation.

## 11. Current Status

The project currently has a working command-line scanner.

The FastAPI backend, database, API endpoints, authentication, and backend test suite have not yet been implemented.

This document describes the planned architecture, not completed functionality.
