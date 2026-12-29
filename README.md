\# SentinelStack



\*\*A Python-based website security monitoring tool.\*\*



SentinelStack performs basic security checks on a website and stores scan results in JSON reports. It also provides scan history and comparison functionality to help identify changes between scans.



\## Features



\- \*\*Website Availability:\*\* Checks whether a website responds to HTTP requests.

\- \*\*DNS Lookup:\*\* Retrieves the domain's IP address.

\- \*\*SSL Certificate Check:\*\* Checks certificate validity and expiration.

\- \*\*Security Headers:\*\* Checks for the presence of selected HTTP security headers.

\- \*\*Scan History:\*\* Stores and displays previous scan results.

\- \*\*Scan Comparison:\*\* Compares two scans to identify configuration changes.

\- \*\*JSON Reports:\*\* Saves scan results locally.



\## Project Structure



```text

SentinelStack/

├── StackScanner.py

├── requirements.txt

├── README.md

├── scanner/

│   ├── \_\_init\_\_.py

│   ├── website.py

│   ├── dns.py

│   ├── ssl\_checker.py

│   ├── headers.py

│   ├── history.py

│   └── compare.py

├── tests/

└── reports/

```



\## Installation



1\. Clone the repository:



&#x20;  ```bash

&#x20;  git clone https://github.com/FILLERNEEL/SentinelStack.git

&#x20;  cd SentinelStack

&#x20;  ```



2\. Install dependencies:



&#x20;  ```bash

&#x20;  python -m pip install -r requirements.txt

&#x20;  ```



\## Usage



Run the application:



```bash

python StackScanner.py

```



Follow the menu to scan a website, view scan history, or exit.



\## Limitations



SentinelStack is an educational project and a basic website configuration monitoring tool. It is not a comprehensive vulnerability scanner or penetration-testing tool.



\- Security header checks assess header presence, not the strength of their policies.

\- DNS checks currently retrieve a basic IPv4 address.

\- Scan results depend on the website's configuration and network conditions.



\## Technologies



\- Python

\- Requests

\- Socket

\- SSL

\- JSON



\## Disclaimer



Only scan websites you own or have explicit permission to assess.



\## Author



Neeladitya Dhar

