
import requests

def check_headers(domain):

    try:
        url = "https://" + domain

        response = requests.get(url, timeout=10)

        security_headers = {
            "Strict-Transport-Security": "missing",
            "Content-Security-Policy": "missing",
            "X-Content-Type-Options": "missing",
            "X-Frame-Options": "missing"
        }

        for header in security_headers:

            if header in response.headers:
                security_headers[header] = "present"

        return {
            "domain": domain,
            "status_code": response.status_code,
            "final_url": response.url,
            "headers": security_headers,
            "success": True
        }

    except requests.exceptions.RequestException as error:

        return {
            "domain": domain,
            "success": False,
            "error": str(error)
        }
