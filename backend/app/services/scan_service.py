from backend.app.core.security import validate_target_url


def run_scan(url: str) -> dict:
    """
    Validate a target URL before starting a security scan.
    """

    validated_url = validate_target_url(url)

    return {
        "target": validated_url,
        "status": "validated",
        "message": "Target passed initial security validation."
    }