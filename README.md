# Multithreaded TCP Port Scanner

A multithreaded TCP port scanner written in Python that performs fast concurrent port scanning, banner grabbing, service identification, risk classification, and exports scan results to CSV.

---

## Features

- Fast multithreaded TCP port scanning
- IP address and port validation
- Banner grabbing
- HTTP Server header extraction
- Service identification
- Risk classification
- CSV report generation
- Colored terminal output

---

## Technologies Used

- Python 3
- Socket Programming
- ThreadPoolExecutor
- Colorama
- CSV

---

## Project Structure

```
scanner.py      # Main scanner
banner.py       # Banner grabbing
exporter.py     # CSV exporting
ports.py        # Service and risk database
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Multithreaded-Port-Scanner.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run:

```bash
python scanner.py
```

Example:

```
Enter IP Address: 127.0.0.1
Enter Starting Port: 20
Enter Ending Port: 100
```

---

## Example Output

```
============================================================
                MULTITHREADED PORT SCANNER
============================================================

Port      Service      Risk        Status      Banner
------------------------------------------------------------
22        SSH          Medium      Open        OpenSSH_10.2
80        HTTP         Low         Open        nginx
443       HTTPS        Low         Open        Apache
```

A CSV report is automatically generated inside the `results/` folder.

---

## How It Works

1. Validates the target IP address.
2. Creates a pool of worker threads.
3. Concurrently scans every port in the specified range.
4. Detects open ports.
5. Attempts to grab service banners.
6. Maps ports to known services.
7. Assigns a default security risk level.
8. Exports results to a CSV report.

---

## Future Improvements

- CIDR subnet scanning
- OS fingerprinting
- TLS certificate inspection
- CVE lookup
- Excel report generation
- Command-line interface (argparse)
- Logging
- IPv6 support

---

## Disclaimer

This project is intended for educational purposes and should only be used on systems and networks that you own or have explicit permission to test.