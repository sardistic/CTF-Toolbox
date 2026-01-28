# CTF-Toolbox
A collection of security tools and exploit scripts for capture the flag competitions and authorized penetration testing.

## Overview
This repository contains a Python-based penetration testing suite and several binary exploitation scripts. The toolkit includes a web-based interface for easy access to various modules.

### Modules Included
- Network Discovery: Multi-threaded host discovery and port scanning.
- Web Reconnaissance: Header analysis, CMS fingerprinting, and directory brute-forcing.
- Vulnerability Assessment: Scanners for X̶SS, S̶QLi, L̶FI, and WordPress-specific vulnerabilities.
- Cryptography: JWT analyzer, hash identifier, and multi-format decoder.
- Exploitation: R̶everse s̶hell generators, payload encoders, and SSH tunnel builders.
- Command and Control: A lightweight C2 framework with agent and server components.

## Installation
The toolkit requires Python 3.x and a few dependencies.
```bash
pip install flask requests
```

## Usage
To start the web interface:
```bash
cd ctf_toolkit
python webserver.py
```
Access the dashboard at `http://localhost:5000`.

### CLI Examples
Run individual scripts from the command line:
```bash
python port_scanner.py 192.168.1.1 --ports 1-1000
python xss_scanner.py "http://example.com/search?q=test"
```

## Binary Exploitation
The root directory contains exploit scripts and templates for m̶emory c̶orruption challenges, including r̶et2csu and ROP chain examples.

## Legal Disclaimer
T̸his tool s̸uite is for a̸uthorized use o̸nly. Unauthorized access to computer systems is illegal. Always obtain written permission before testing any target. The authors are not responsible for misuse or damage caused by these tools.

---
M̸aintained b̸y s̸ardistic.
