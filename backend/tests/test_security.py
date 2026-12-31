
import socket

import pytest

from backend.app.core.security import validate_target_url


@pytest.mark.parametrize("url", [
    "",
    "ftp://example.com",
    "http://localhost",
    "http://127.0.0.1",
    "http://192.168.1.1",
    "http://example.com:8080",
    "http://user:password@example.com",
    "http://intranet",
])
def test_rejects_invalid_urls(url):
    with pytest.raises(ValueError):
        validate_target_url(url)


def test_accepts_public_domain(monkeypatch):
    fake_address = (
        socket.AF_INET,
        socket.SOCK_STREAM,
        6,
        "",
        ("93.184.216.34", 80)
    )

    monkeypatch.setattr(
        "backend.app.core.security.socket.getaddrinfo",
        lambda *args, **kwargs: [fake_address]
    )

    result = validate_target_url("http://example.com")

    assert result == "http://example.com"


def test_rejects_domain_resolving_to_private_ip(monkeypatch):
    fake_address = (
        socket.AF_INET,
        socket.SOCK_STREAM,
        6,
        "",
        ("127.0.0.1", 80)
    )

    monkeypatch.setattr(
        "backend.app.core.security.socket.getaddrinfo",
        lambda *args, **kwargs: [fake_address]
    )

    with pytest.raises(ValueError):
        validate_target_url("http://example.com")
