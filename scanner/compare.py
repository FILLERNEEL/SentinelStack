from scanner.history import get_latest_two_scans


def compare_scans(domain):

    scans = get_latest_two_scans(domain)

    if scans is None:
        print("Not enough scans to compare.")
        return

    previous = scans[0]
    latest = scans[1]

    print("\n========== SCAN COMPARISON ==========")

    # DNS COMPARISON
    old_ip = previous["dns"]["ip_address"]
    new_ip = latest["dns"]["ip_address"]

    print("\nDNS CHECK")

    if old_ip == new_ip:
        print("DNS: No change")
    else:
        print("DNS changed!")
        print("Previous:", old_ip)
        print("Current:", new_ip)

    # WEBSITE COMPARISON
    print("\nWEBSITE CHECK")

    old_available = previous["website"]["available"]
    new_available = latest["website"]["available"]

    if old_available != new_available:
        print("Website availability changed!")
        print("Previous:", old_available)
        print("Current:", new_available)
    else:
        print("Website availability: No change")

    old_status = previous["website"]["status_code"]
    new_status = latest["website"]["status_code"]

    if old_status != new_status:
        print("HTTP status code changed!")
        print("Previous:", old_status)
        print("Current:", new_status)
    else:
        print("HTTP status code: No change")

    # SSL COMPARISON
    old_ssl = previous["ssl"]["valid"]
    new_ssl = latest["ssl"]["valid"]

    print("\nSSL CHECK")

    if old_ssl == new_ssl:
        print("SSL validity: No change")
    else:
        print("SSL validity changed!")
        print("Previous:", old_ssl)
        print("Current:", new_ssl)


    old_days = previous["ssl"].get("days_remaining")
    new_days = latest["ssl"].get("days_remaining")

    print("\nSSL EXPIRY CHECK")

    if old_days is not None and new_days is not None:

        print("Previous days remaining:", old_days)
        print("Current days remaining:", new_days)

        if new_days <= 30:
            print("WARNING: SSL certificate expires within 30 days!")

        elif new_days < old_days:
            print("SSL certificate expiry is approaching.")

        else:
            print("SSL expiry status: No decrease detected.")

    else:
        print("SSL expiry information unavailable.")

        # SECURITY HEADER COMPARISON
    old_headers = previous["headers"].get("headers")
    new_headers = latest["headers"].get("headers")

    print("\nSECURITY HEADER CHANGES")

    if old_headers is not None and new_headers is not None:

        for header in old_headers:

            old_status = old_headers[header]
            new_status = new_headers[header]

            if old_status == new_status:
                continue

            print("\n", header)

            if old_status == "missing" and new_status == "present":
                print("IMPROVEMENT: Security header added!")

            elif old_status == "present" and new_status == "missing":
                print("WARNING: Security header removed!")

            else:
                print("Header status changed.")

            print("Previous:", old_status)
            print("Current:", new_status)

    else:
        print("Security header information unavailable.")

    print("\n=====================================")