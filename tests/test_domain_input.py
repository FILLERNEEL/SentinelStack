import json

import pytest

import StackScanner


@pytest.mark.parametrize(
    "typed, domain",
    [
        ("example.com", "example.com"),
        ("localhost:8443", "localhost"),
        ("https://example.com/login", "example.com"),
        ("example.com/?next=https://other.com", "example.com"),
        ("https://user:pass@example.com:8443/login", "example.com"),
        ("https://user:p@ss@example.com/login", "example.com"),
    ],
)
def test_scan_accepts_domain_or_url(tmp_path, monkeypatch, typed, domain):
    failed = {"available": False, "success": False, "valid": False}
    for check in ("check_website", "check_dns", "check_ssl", "check_headers"):
        monkeypatch.setattr(StackScanner, check, lambda domain: failed)
    monkeypatch.setattr("builtins.input", lambda prompt: typed)
    monkeypatch.chdir(tmp_path)

    StackScanner.scan_website()

    [report] = (tmp_path / "reports").iterdir()
    assert json.loads(report.read_text())["domain"] == domain


def test_malformed_url_normalizes_to_empty_instead_of_crashing():
    # "https://[::1" is an unterminated IPv6 bracket; urlsplit raises ValueError.
    assert StackScanner.normalize_domain("https://[::1") == ""


def test_compare_accepts_url(monkeypatch):
    answers = iter(["3", "https://example.com/login", "4"])
    compared = []
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    monkeypatch.setattr(StackScanner, "compare_scans", compared.append)

    StackScanner.main()

    assert compared == ["example.com"]
