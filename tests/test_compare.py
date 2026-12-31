import json

import pytest

from scanner.compare import compare_scans

PRESENT = {"success": True, "headers": {"X-Frame-Options": "present"}}
MISSING = {"success": True, "headers": {"X-Frame-Options": "missing"}}
FAILED = {"success": False, "error": "connection timed out"}


@pytest.fixture
def compare(tmp_path, monkeypatch, capsys):
    """Save two reports with the given header results, return the printed comparison."""

    def run(previous, latest):
        monkeypatch.chdir(tmp_path)
        (tmp_path / "reports").mkdir()

        for number, headers in enumerate((previous, latest), start=1):
            report = {
                "domain": "example.com",
                "website": {"available": True, "status_code": 200},
                "dns": {"ip_address": "192.0.2.1"},
                "ssl": {"valid": True, "days_remaining": 90},
                "headers": headers,
            }
            path = tmp_path / "reports" / f"example_com_{number}.json"
            path.write_text(json.dumps(report))

        compare_scans("example.com")
        return capsys.readouterr().out

    return run


@pytest.mark.parametrize(
    "previous, latest",
    [(PRESENT, FAILED), (FAILED, PRESENT), (FAILED, FAILED)],
)
def test_failed_header_check_is_reported_as_unavailable(compare, previous, latest):
    assert "Security header information unavailable." in compare(previous, latest)


def test_removed_header_is_reported(compare):
    assert "WARNING: Security header removed!" in compare(PRESENT, MISSING)
