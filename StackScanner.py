
from datetime import datetime
import json
import os
import re
from urllib.parse import urlsplit

from scanner.history import display_scan_history
from scanner.website import check_website
from scanner.dns import check_dns
from scanner.ssl_checker import check_ssl
from scanner.headers import check_headers
from scanner.compare import compare_scans


def normalize_domain(value):

    value = value.strip()
    # Prepend "//" so a bare "host[:port]" parses as the authority, not a path.
    if not re.match(r"[a-z][a-z0-9+.-]*://|//", value, re.IGNORECASE):
        value = "//" + value
    # The scanners only do https/443, so keep just the host (drop userinfo, port, path).
    try:
        return urlsplit(value).hostname or ""
    except ValueError:
        # Malformed URL (e.g. "https://[::1"); let the empty-domain path handle it.
        return ""


def scan_website():

    print("=" * 45)
    print("       SENTINELSTACK SECURITY SCANNER")
    print("=" * 45)

    domain = normalize_domain(input("\nEnter website domain: "))

    if not domain:
        print("Please enter a domain.")
        return

    # 1. WEBSITE AVAILABILITY
    print("\n[1] WEBSITE AVAILABILITY")

    website_result = check_website(domain)

    if website_result["available"]:
        print("URL:", website_result.get("final_url", domain))
        print("Status Code:", website_result["status_code"])
        print("Result: Website is responding")
    else:
        print("Website Check Failed:", website_result.get("error"))

    # 2. DNS CHECK
    print("\n[2] DNS CHECK")

    dns_result = check_dns(domain)

    if dns_result["success"]:
        print("Domain:", dns_result["domain"])
        print("IP Address:", dns_result["ip_address"])
        print("Result: DNS resolution successful")
    else:
        print("DNS resolution failed")

    # 3. SSL CHECK
    print("\n[3] SSL CERTIFICATE CHECK")

    ssl_result = check_ssl(domain)

    if ssl_result["valid"]:
        print("SSL Certificate: Valid")
        print("Expiry Date:", ssl_result["expiry_date"])
        print("Days Remaining:", ssl_result["days_remaining"])
    else:
        print("SSL Check Failed:", ssl_result.get("error"))

    # 4. SECURITY HEADERS
    print("\n[4] HTTP SECURITY HEADERS")

    header_result = check_headers(domain)

    if header_result["success"]:
        for header, status in header_result["headers"].items():
            print(f"[{status.upper()}] {header}")
    else:
        print("Header Check Failed:", header_result.get("error"))

    # 5. COMBINE SCAN RESULTS
    scan_report = {
        "domain": domain,
        "website": website_result,
        "dns": dns_result,
        "ssl": ssl_result,
        "headers": header_result
    }

    # SAVE REPORT AS JSON
    os.makedirs("reports", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_domain = domain.replace(".", "_")
    filename = safe_domain + "_" + timestamp + ".json"

    filepath = os.path.join("reports", filename)

    with open(filepath, "w") as file:
        json.dump(scan_report, file, indent=4)

    print("\nReport saved successfully:", filepath)
    print("\nCENTRAL SCAN REPORT CREATED")
    print(scan_report)

    print("\n" + "=" * 45)
    print("          SCAN COMPLETED")
    print("=" * 45)


def main():

    while True:

        print("\n" + "=" * 45)
        print("       SENTINELSTACK SECURITY SCANNER")
        print("=" * 45)

        print("\n1. Scan a website")
        print("2. View scan history")
        print("3. Compare two scans")
        print("4. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            scan_website()

        elif choice == "2":
            display_scan_history()

        elif choice == "3":
            domain = normalize_domain(input("\nEnter website domain to compare: "))
            compare_scans(domain)

        elif choice == "4":
            print("Exiting SentinelStack...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
