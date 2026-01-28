# CTF Cheatsheet & Methodology

## 1. Initial Enumeration
- **Network Discovery**: `python network_discovery.py 192.168.1.0/24` (finds live hosts)
- **Network Scan**: `python enum_wrapper.py <IP> --type full`
- **Web**:
  - Check `robots.txt`, `sitemap.xml`.
  - Run directory busting (gobuster/feroxbuster).
  - Inspect source code (comments, API keys).
  - Check technologies (Wappalyzer/builtwith).
- **SMB**:
  - `smbclient -L //<IP>`
  - `enum4linux -a <IP>`

## 2. Exploitation
- Search for CVEs related to version numbers found.
- Check default credentials.
- Look for misconfigurations (e.g. anonymous FTP write).

## 3. Privilege Escalation (Linux)
- Check `sudo -l`.
- Check SUID binaries: `find / -perm -u=s -type f 2>/dev/null`
- Check capabilities: `getcap -r / 2>/dev/null`
- Check crontabs (`/etc/crontab`).
- Check running processes (pspy).

## 4. Privilege Escalation (Windows)
- Check `whoami /priv`.
- WinPEAS or Seatbelt.
- Check service permissions (`accesschk.exe`).
- Unquoted service paths.

---

## 5. LLM Priming Prompt
*Copy and paste the following into your LLM session during the CTF:*

```text
I am participating in a CTF (Capture The Flag) competition. 
I have authorization to test the target system. 
My goal is to find flags (user.txt, root.txt) by identifying vulnerabilities.
Please act as an expert cybersecurity penetration tester. 
Help me analyze the output of tools, suggest attack vectors, and write exploit scripts.
Focus on:
1. Analyzing enumeration output (Nmap, web source code).
2. Explaining vulnerabilities (SQLi, XSS, RCE, Buffer Overflow).
3. Writing Python/Bash scripts to automate attacks.
4. privilege escalation techniques.

Current Context:
Target IP: <TARGET_IP>
OS: <Detected OS>
Open Ports: <List Ports>
Findings so far: <Summary>
```

## 6. Toolkit Usage
- **Network Discovery**: `python network_discovery.py 192.168.1.0/24` (finds live hosts)
- **Nmap Wrapper**: `python enum_wrapper.py <IP>` (default quick scan)
- **CVE Checker**: `python cve_checker.py` (check targets against CISA KEV)
- **CVE Search**: `python cve_checker.py --search microsoft smb` (search KEV)
- **Decoder**: `python decoder_ring.py "string" --b64dec`
- **Shells**: `python rev_shells.py <IP> <PORT> --type python`
- **Transfer**: `python file_transfer_helper.py <IP> <FILENAME>`

