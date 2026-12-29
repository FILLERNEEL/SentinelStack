
import ssl
import socket
from datetime import datetime, timezone

def check_ssl(domain):

    try:
        context = ssl.create_default_context()

        with socket.create_connection((domain, 443), timeout=10) as connection:

            with context.wrap_socket(connection, server_hostname=domain) as secure_socket:

                certificate = secure_socket.getpeercert()

                expiry_date = datetime.strptime(
                    certificate["notAfter"],
                    "%b %d %H:%M:%S %Y %Z"
                ).replace(tzinfo=timezone.utc)

                days_remaining = (
                    expiry_date - datetime.now(timezone.utc)
                ).days

                return {
                    "domain": domain,
                    "valid": True,
                    "expiry_date": expiry_date.isoformat(),
                    "days_remaining": days_remaining
                }

    except (ssl.SSLError, socket.error, ValueError, KeyError) as error:

        return {
            "domain": domain,
            "valid": False,
            "error": str(error)
        }
