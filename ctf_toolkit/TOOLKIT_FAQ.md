# CTF Toolkit - FAQ & Quick Reference

## 📚 Table of Contents
- [Network Discovery & Scanning](#network-discovery--scanning)
- [Enumeration & Reconnaissance](#enumeration--reconnaissance)
- [Cryptography & Encoding](#cryptography--encoding)
- [Exploitation Tools](#exploitation-tools)
- [Vulnerability Assessment](#vulnerability-assessment)

---

## Network Discovery & Scanning

### 🔍 network_discovery.py
**What does it do?**  
Fast multi-threaded ping sweep to discover live hosts on a network.

**When should I use it?**  
When you have network access and need to quickly map out all active hosts in a subnet.

**Common commands:**
```bash
# Scan Class C network
python network_discovery.py 192.168.1.0/24

# Scan with custom threads
python network_discovery.py 192.168.1.0/24 --threads 100
```

**Pro tip:** Use 50-100 threads for best balance of speed and accuracy.

---

### 🚪 port_scanner.py
**What does it do?**  
Scans target hosts for open TCP ports and identifies common services.

**When should I use it?**  
After discovering hosts with network_discovery.py, or when you need quick port enumeration.

**Common commands:**
```bash
# Scan top 1000 ports
python port_scanner.py 192.168.1.1

# Scan specific port range
python port_scanner.py 192.168.1.1 --ports 1-65535

# Scan specific ports
python port_scanner.py 192.168.1.1 --ports 22,80,443,8080

# Faster scan (lower timeout)
python port_scanner.py 192.168.1.1 --timeout 0.5
```

**Pro tip:** The tool generates an nmap follow-up command for deeper enumeration of discovered ports.

---

## Enumeration & Reconnaissance

### 🔬 enum_wrapper.py
**What does it do?**  
Wraps common nmap scans with preset configurations. Automatically creates organized output directories.

**When should I use it?**  
When you want standardized nmap scans with consistent output formatting.

**Common commands:**
```bash
# Quick default scan (top 1000 ports with scripts)
python enum_wrapper.py 192.168.1.1

# Full port scan (all 65535 ports)
python enum_wrapper.py 192.168.1.1 --type full

# UDP scan (top 100 UDP ports)
python enum_wrapper.py 192.168.1.1 --type udp

# Run all scan types
python enum_wrapper.py 192.168.1.1 --type all
```

**Output:** Creates `scans_<TARGET_IP>` directory with organized results.

**Pro tip:** Run quick scan first, then full scan on interesting targets.

---

### 🌐 web_recon.py
**What does it do?**  
Basic web reconnaissance - checks headers, common files, and attempts CMS fingerprinting.

**When should I use it?**  
When you discover HTTP/HTTPS services and want initial reconnaissance.

**Common commands:**
```bash
# Scan a web server
python web_recon.py http://192.168.1.1

# Or just provide IP (defaults to HTTP)
python web_recon.py 192.168.1.1
```

**What it checks:**
- Server headers (Server, X-Powered-By, etc.)
- Common files: robots.txt, sitemap.xml, .git/, .env, composer.json, package.json
- CMS fingerprinting: WordPress, Joomla, Drupal

**Pro tip:** Always check robots.txt and .git/ - they often leak valuable info.

---

## Cryptography & Encoding

### 🔐 decoder_ring.py
**What does it do?**  
Encode/decode common formats: Base64, URL encoding, Hex, ROT13.

**When should I use it?**  
When you encounter encoded strings in web params, cookies, source code, or CTF flags.

**Common commands:**
```bash
# Base64 decode
python decoder_ring.py "SGVsbG8gV29ybGQ=" --b64dec

# Base64 encode
python decoder_ring.py "Hello World" --b64enc

# URL decode
python decoder_ring.py "hello%20world" --urldec

# Hex decode
python decoder_ring.py "48656c6c6f" --hexdec

# ROT13
python decoder_ring.py "Uryyb Jbeyq" --rot13

# Pipe from stdin
echo "SGVsbG8=" | python decoder_ring.py --b64dec
```

**Pro tip:** Use `--b64dec` multiple times in a row for layered encoding.

---

### 🔑 hash_judge.py
**What does it do?**  
Identifies hash types by analyzing length and format. Provides hashcat mode numbers.

**When should I use it?**  
When you find a hash and need to know what algorithm it uses.

**Common commands:**
```bash
# Identify a hash
python hash_judge.py 5f4dcc3b5aa765d61d8327deb882cf99

# From stdin
echo "5f4dcc3b5aa765d61d8327deb882cf99" | python hash_judge.py
```

**Supported hashes:**
- MD5 (32 hex chars) - Hashcat mode: 0
- NTLM (32 hex chars) - Hashcat mode: 1000
- SHA1 (40 hex chars) - Hashcat mode: 100
- SHA-256 (64 hex chars) - Hashcat mode: 1400
- SHA-512 (128 hex chars) - Hashcat mode: 1700
- Bcrypt ($2a$, $2y$, $2b$) - Hashcat mode: 3200
- MD5 Crypt ($1$) - Hashcat mode: 500
- SHA-512 Crypt ($6$) - Hashcat mode: 1800

**Pro tip:** Use the hashcat mode number directly in your cracking command.

---

## Exploitation Tools

### 🐚 reverse_shell_gen.py
**What does it do?**  
Generates reverse shell payloads for multiple languages and platforms.

**When should I use it?**  
When you have code execution (RCE, file upload, command injection) and need a reverse shell.

**Common commands:**
```bash
# Generate all shell types
python reverse_shell_gen.py 192.168.1.100 4444

# Generate specific type only
python reverse_shell_gen.py 192.168.1.100 4444 --type bash
python reverse_shell_gen.py 192.168.1.100 4444 --type python
python reverse_shell_gen.py 192.168.1.100 4444 --type php
python reverse_shell_gen.py 192.168.1.100 4444 --type powershell

# URL encode payload (for web injection)
python reverse_shell_gen.py 192.168.1.100 4444 --type bash --urlencode
```

**Supported languages:**
- Bash
- Netcat (multiple variants)
- Python 2 & 3
- PHP
- PowerShell
- Perl
- Ruby

**Pro tip:** Always start your listener first: `nc -lvnp 4444`

---

### 📁 file_transfer_helper.py
**What does it do?**  
Generates file transfer commands for both Linux and Windows targets.

**When should I use it?**  
When you have shell access and need to transfer exploits, scripts, or tools to the target.

**Common commands:**
```bash
# Generate transfer commands
python file_transfer_helper.py 192.168.1.100 exploit.exe

# Custom port
python file_transfer_helper.py 192.168.1.100 linpeas.sh --port 8080
```

**Output includes:**
- HTTP server command (attacker side)
- wget/curl commands (Linux victim)
- certutil/IWR/WebClient commands (Windows victim)

**Pro tip:** Start your HTTP server: `python3 -m http.server 8000`

---

### 🔧 tunnel_builder.py
**What does it do?**  
Generates SSH tunnel commands for port forwarding (local, remote, dynamic/SOCKS).

**When should I use it?**  
When you need to pivot through a compromised host to access internal services.

**Common commands:**
```bash
# Local port forward (access remote service locally)
python tunnel_builder.py local 192.168.1.1 8080 8080

# Remote port forward (expose your service to victim network)
python tunnel_builder.py remote 192.168.1.1 9001 localhost 80

# Dynamic SOCKS proxy (for proxychains)
python tunnel_builder.py dynamic 192.168.1.1 1080
```

**Tunnel types:**
- **Local**: Access victim's services through local port
- **Remote**: Expose your services to victim network
- **Dynamic**: SOCKS proxy for full network pivoting

**Pro tip:** Use with proxychains for full network access: `proxychains nmap 192.168.1.0/24`

---

## Vulnerability Assessment

### 🛡️ cve_checker.py
**What does it do?**  
Checks discovered services against CISA's Known Exploited Vulnerabilities (KEV) catalog.

**When should I use it?**  
After enumeration to identify which services might have known CVEs.

**Common commands:**
```bash
# Check hardcoded network targets
python cve_checker.py

# Fetch and search CISA KEV database
python cve_checker.py --fetch-kev
python cve_checker.py --search microsoft smb
python cve_checker.py --search unifi
```

**Checks for:**
- SMB vulnerabilities (EternalBlue, SMBGhost)
- UniFi vulnerabilities (RCE, privilege escalation)
- Common web vulnerabilities (Log4Shell)
- RDP vulnerabilities (BlueKeep)
- IP camera vulnerabilities

**Pro tip:** Use `--search` to find CVEs for specific products/vendors.

---

### 🎯 unifi_cve_checker.py
**What does it do?**  
Specifically tests UniFi devices for CVE-2025-52665 (unauthenticated RCE).

**When should I use it?**  
When you discover UniFi controllers or UniFi OS devices during enumeration.

**Common commands:**
```bash
# Check UniFi controller
python unifi_cve_checker.py 192.168.1.1

# Custom port
python unifi_cve_checker.py 192.168.1.1 --port 8443
```

**Tests for:**
- CVE-2025-52665 (Unauthenticated RCE via backup API)
- Version disclosure
- Accessible API endpoints

**Pro tip:** UniFi controllers often run on ports 443, 8443, and 8080.

---

## 🎓 Common Workflows

### Initial Network Assessment
```bash
# 1. Discover live hosts
python network_discovery.py 192.168.1.0/24

# 2. Port scan interesting targets
python port_scanner.py 192.168.1.1

# 3. Deep enumeration
python enum_wrapper.py 192.168.1.1 --type all

# 4. Check for CVEs
python cve_checker.py
```

### Web Application Testing
```bash
# 1. Initial recon
python web_recon.py http://target.com

# 2. Follow up with directory busting
gobuster dir -u http://target.com -w /path/to/wordlist

# 3. If you find RCE
python reverse_shell_gen.py <YOUR_IP> 4444
```

### Post-Exploitation
```bash
# 1. Transfer tools to target
python file_transfer_helper.py <YOUR_IP> linpeas.sh

# 2. Setup tunnel for pivoting
python tunnel_builder.py dynamic <VICTIM_IP> 1080

# 3. Enumerate internal network through pivot
proxychains python network_discovery.py 192.168.1.0/24
```

---

## 🔧 Dependencies

Most tools use Python standard library, but some require:
```bash
pip install requests  # For web_recon.py
```

Nmap is required for `enum_wrapper.py`

---

## ⚠️ Legal Disclaimer

**IMPORTANT:** These tools are for authorized security testing only. Always obtain written permission before testing systems you do not own. Unauthorized access is illegal.

---

## 📝 Quick Tips

1. **Always start with network_discovery.py** to map the target network
2. **Chain tools together** - output of one tool informs the next
3. **Save all output** - grep through logs later for missed details
4. **Read the tool output** - many tools suggest next steps
5. **Start listeners before shells** - `nc -lvnp 4444` before executing reverse shell
6. **Use HTTPS for UniFi** - UniFi controllers typically use HTTPS (port 443/8443)
7. **Check CVEs early** - knowing vulnerabilities guides your approach
8. **Document everything** - keep notes on what works and what doesn't

---

**Last Updated:** 2026-01-16  
**Toolkit Version:** 1.0  
**Total Tools:** 11
