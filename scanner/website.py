
import requests

def check_website(domain):

    try:
        response = requests.get(
            "https://" + domain,
            timeout=10
        )

        return {
            "domain": domain,
            "status_code": response.status_code,
            "available": True
        }

    except requests.exceptions.RequestException as error:

        return {
            "domain": domain,
            "status_code": None,
            "available": False,
            "error": str(error)
        }
