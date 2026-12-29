
import os
import json


def get_scan_history():

    reports_folder = "reports"
    history = []

    if not os.path.exists(reports_folder):
        return history

    for filename in sorted(os.listdir(reports_folder)):

        if filename.endswith(".json"):

            filepath = os.path.join(reports_folder, filename)

            with open(filepath, "r") as file:
                report = json.load(file)

            history.append(report)

    return history


def get_domain_history(domain):

    history = get_scan_history()

    domain_history = []

    for report in history:

        if report["domain"] == domain:
            domain_history.append(report)

    return domain_history

def get_latest_two_scans(domain):

    scans = get_domain_history(domain)

    if len(scans) < 2:
        return None

    latest_two = scans[-2:]

    return latest_two

def display_scan_history():

    history = get_scan_history()

    print("\n========== SCAN HISTORY ==========")

    if not history:
        print("No previous scans found.")
        return

    for index, report in enumerate(history, start=1):

        print(f"\nScan {index}")
        print("Domain:", report["domain"])
        print("Website Status:", report["website"]["status_code"])
        print("DNS:", report["dns"]["ip_address"])
        print("SSL Valid:", report["ssl"]["valid"])
        print("SSL Days Remaining:", report["ssl"].get("days_remaining", "N/A"))

    print("\n==================================")
