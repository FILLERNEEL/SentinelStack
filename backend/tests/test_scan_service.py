import pytest

from backend.app.services.scan_service import run_scan


def test_run_scan_accepts_validated_url(monkeypatch):
    def fake_validate(url):
        return url

    monkeypatch.setattr(
        "backend.app.services.scan_service.validate_target_url",
        fake_validate
    )

    result = run_scan("https://example.com")

    assert result["target"] == "https://example.com"
    assert result["status"] == "validated"


def test_run_scan_rejects_invalid_url():
    with pytest.raises(ValueError):
        run_scan("http://localhost")