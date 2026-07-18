# NetProbe

> A multithreaded TCP port scanner built with Python for concurrent port scanning, banner grabbing, service identification, risk classification, and CSV report generation.

---

## Overview

NetProbe is a multithreaded TCP port scanner developed in Python to explore networking fundamentals, socket programming, concurrency, and basic cybersecurity concepts.

The scanner performs concurrent TCP port scanning, identifies common services, attempts to retrieve service banners, classifies the default security risk associated with detected services, and exports the scan results to a CSV report.

This project was built from scratch as a learning project without using external port scanning libraries.

---

## Features

- Multithreaded TCP port scanning
- IP address validation
- Port range validation
- Banner grabbing
- HTTP Server header extraction
- Service identification
- Default security risk classification
- CSV report generation
- Colored terminal output
- Modular project architecture

---

## Skills Demonstrated

- TCP Socket Programming
- Concurrent Programming using `ThreadPoolExecutor`
- Network Service Discovery
- Banner Grabbing
- Basic Protocol Awareness (HTTP & SSH)
- CSV File Handling
- Modular Python Project Design
- Error Handling and Input Validation

---

## Technologies Used

- Python 3
- Socket Programming
- `concurrent.futures.ThreadPoolExecutor`
- Colorama
- CSV Module
- IPAddress Module

---

## Project Structure

```
NetProbe/
│
├── scanner.py          # Main scanning logic
├── banner.py           # Banner grabbing functions
├── exporter.py         # CSV export
├── ports.py            # Service and risk database
├── results/            # Generated scan reports
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/NetProbe.git
```

Move into the project directory:

```bash
cd NetProbe
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the scanner:

```bash
python scanner.py
```

Example:

```
Enter Target IP Address: 127.0.0.1
Enter Starting Port: 20
Enter Ending Port: 100
```

---

## Example Output

```
============================================================    
          Multithreaded TCP Port Scanner
============================================================

Port      Service      Risk        Status      Banner
------------------------------------------------------------
22        SSH          Medium      Open        OpenSSH_10.2
80        HTTP         Low         Open        nginx
443       HTTPS        Low         Open        Apache
```

After every scan, a CSV report is automatically generated inside the `results/` directory.

---

## How It Works

1. Validates the supplied IP address.
2. Validates the requested port range.
3. Creates a pool of worker threads.
4. Concurrently scans each TCP port.
5. Detects open ports.
6. Attempts to retrieve service banners.
7. Maps detected ports to common services.
8. Assigns a default security risk level.
9. Displays formatted results in the terminal.
10. Exports the results to a CSV report.

---

## Current Risk Classification

| Risk | Typical Services |
|------|------------------|
| 🟢 Low | HTTP, HTTPS, DNS |
| 🟡 Medium | SSH, FTP, SMTP, POP3, IMAP |
| 🟠 High | MySQL, PostgreSQL, Redis |
| 🔴 Critical | Telnet, SMB, RDP |

> **Note:** These are default exposure risk levels based on commonly accepted security practices and should not be interpreted as vulnerability assessments.

---

## Roadmap

- [ ] CIDR subnet scanning
- [ ] TLS certificate inspection
- [ ] Service fingerprinting
- [ ] CVE lookup
- [ ] Excel report generation
- [ ] Command-line interface using `argparse`
- [ ] Logging support
- [ ] IPv6 support

---

## Disclaimer

This project is intended for educational purposes only.
Only scan systems and networks that you own or have explicit permission to test.
Unauthorized scanning may violate organizational policies or local laws.

