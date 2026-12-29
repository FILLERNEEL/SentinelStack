
import socket

def check_dns(domain):

    try:
        ip = socket.gethostbyname(domain)

        return {
            "domain": domain,
            "ip_address": ip,
            "success": True
        }

    except socket.gaierror:

        return {
            "domain": domain,
            "ip_address": None,
            "success": False
        }
