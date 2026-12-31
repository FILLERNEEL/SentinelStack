
import ipaddress
import re
import socket

from urllib.parse import urlsplit


def validate_target_url(url: str) -> str:
    """Validate a website URL and reject non-public destinations."""

    if not isinstance(url, str) or not url.strip():
        raise ValueError("URL cannot be empty.")

    try:
        parsed = urlsplit(url.strip())

        if parsed.scheme not in ("http", "https"):
            raise ValueError("Only HTTP and HTTPS are allowed.")

        hostname = parsed.hostname

        if not hostname:
            raise ValueError("A valid hostname is required.")

        if parsed.username or parsed.password:
            raise ValueError("URL credentials are not allowed.")

        hostname = hostname.rstrip(".").lower()

        if hostname == "localhost" or hostname.endswith(".localhost"):
            raise ValueError("Localhost is not allowed.")

        # Reject direct IP address targets.
        try:
            ipaddress.ip_address(hostname)
        except ValueError:
            pass
        else:
            raise ValueError("Direct IP addresses are not allowed.")

        # Validate domain syntax.
        hostname = hostname.encode("idna").decode("ascii")

        if len(hostname) > 253:
            raise ValueError("Hostname is too long.")

        labels = hostname.split(".")

        if len(labels) < 2:
            raise ValueError("A public domain name is required.")

        for label in labels:
            if not re.fullmatch(
                r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?",
                label
            ):
                raise ValueError("Invalid domain name.")

        # Allow only standard web ports.
        port = parsed.port

        if port is not None and port not in (80, 443):
            raise ValueError("Only ports 80 and 443 are allowed.")

        # Resolve DNS and reject non-public IP addresses.
        addresses = socket.getaddrinfo(
            hostname,
            port or (443 if parsed.scheme == "https" else 80),
            type=socket.SOCK_STREAM
        )

        if not addresses:
            raise ValueError("Hostname did not resolve.")

        for address in addresses:
            ip = ipaddress.ip_address(address[4][0])

            if not ip.is_global:
                raise ValueError(
                    "Target resolves to a non-public IP address."
                )

        return parsed.geturl()

    except ValueError:
        raise
    except (socket.gaierror, UnicodeError) as error:
        raise ValueError(
            "Unable to resolve or validate hostname."
        ) from error
