#!/usr/bin/env python3
"""
cve_checker.py - OSINT tool to check discovered services against known CVEs
Uses CISA KEV catalog and common vulnerability patterns
"""
import argparse
import json
import urllib.request
import urllib.error
import ssl

# Known high-value CVEs for common services (manually curated from CISA KEV)
KNOWN_CVES = {
    "smb": [
        {"cve": "CVE-2025-33073", "severity": "HIGH", "desc": "Windows SMB Client Improper Access Control - Privilege Escalation to SYSTEM"},
        {"cve": "CVE-2017-0144", "severity": "CRITICAL", "desc": "EternalBlue - MS17-010 SMBv1 RCE"},
        {"cve": "CVE-2020-0796", "severity": "CRITICAL", "desc": "SMBGhost - SMBv3 RCE"},
    ],
    "unifi": [
        {"cve": "CVE-2025-52665", "severity": "CRITICAL", "desc": "UniFi OS Unauthenticated RCE via backup API"},
        {"cve": "CVE-2024-27981", "severity": "CRITICAL", "desc": "UniFi Network Server Command Injection (Linux)"},
        {"cve": "CVE-2024-42028", "severity": "HIGH", "desc": "UniFi Network Server Local Privilege Escalation"},
    ],
    "http": [
        {"cve": "CVE-2021-44228", "severity": "CRITICAL", "desc": "Log4Shell - Apache Log4j RCE"},
        {"cve": "CVE-2023-44487", "severity": "HIGH", "desc": "HTTP/2 Rapid Reset DoS"},
    ],
    "rdp": [
        {"cve": "CVE-2019-0708", "severity": "CRITICAL", "desc": "BlueKeep - RDP RCE (Windows 7/2008)"},
    ],
    "ipcam": [
        {"cve": "CVE-2025-23123", "severity": "CRITICAL", "desc": "UniFi Protect Camera Heap Buffer Overflow RCE"},
    ],
}

def fetch_cisa_kev():
    """Fetch CISA Known Exploited Vulnerabilities catalog"""
    url = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    try:
        with urllib.request.urlopen(url, timeout=10, context=ctx) as response:
            data = json.loads(response.read().decode())
            return data.get("vulnerabilities", [])
    except Exception as e:
        print(f"[!] Could not fetch CISA KEV: {e}")
        return []

def search_kev_for_product(kev_list, product_keywords):
    """Search KEV list for vulnerabilities matching product keywords"""
    matches = []
    for vuln in kev_list:
        vendor = vuln.get("vendorProject", "").lower()
        product = vuln.get("product", "").lower()
        desc = vuln.get("shortDescription", "").lower()
        
        for keyword in product_keywords:
            if keyword in vendor or keyword in product or keyword in desc:
                matches.append({
                    "cve": vuln.get("cveID"),
                    "vendor": vuln.get("vendorProject"),
                    "product": vuln.get("product"),
                    "desc": vuln.get("shortDescription"),
                    "due_date": vuln.get("dueDate"),
                })
                break
    return matches

def check_target(target_info):
    """Check a target against known CVEs based on detected services"""
    print(f"\n{'='*60}")
    print(f"[*] Checking: {target_info['ip']} ({target_info.get('hostname', 'Unknown')})")
    print(f"{'='*60}")
    
    services = target_info.get("services", [])
    
    for service in services:
        service_lower = service.lower()
        
        # Check local CVE database
        for svc_key, cves in KNOWN_CVES.items():
            if svc_key in service_lower:
                print(f"\n[+] Service detected: {service}")
                print(f"    Potential CVEs to investigate:")
                for cve in cves:
                    severity_color = {
                        "CRITICAL": "\033[91m",  # Red
                        "HIGH": "\033[93m",      # Yellow
                        "MEDIUM": "\033[94m",    # Blue
                    }.get(cve["severity"], "")
                    reset = "\033[0m"
                    print(f"    - {severity_color}{cve['cve']} [{cve['severity']}]{reset}: {cve['desc']}")

def main():
    parser = argparse.ArgumentParser(description="Check targets against CISA KEV and known CVEs")
    parser.add_argument("--fetch-kev", action="store_true", help="Fetch and display CISA KEV stats")
    parser.add_argument("--search", nargs="+", help="Search CISA KEV for keywords (e.g., --search microsoft smb)")
    
    args = parser.parse_args()
    
    if args.fetch_kev or args.search:
        print("[*] Fetching CISA Known Exploited Vulnerabilities catalog...")
        kev = fetch_cisa_kev()
        print(f"[+] Loaded {len(kev)} vulnerabilities from CISA KEV")
        
        if args.search:
            matches = search_kev_for_product(kev, [k.lower() for k in args.search])
            print(f"\n[*] Found {len(matches)} matches for: {', '.join(args.search)}")
            for m in matches[:20]:  # Limit output
                print(f"    - {m['cve']}: {m['vendor']} {m['product']}")
                print(f"      {m['desc'][:100]}...")
        return
    
    # Default: Check our discovered network targets
    print("[*] CVE Checker - Checking discovered network targets")
    print("[*] Based on CISA KEV and known vulnerability databases\n")
    
    targets = [
        {
            "ip": "192.168.1.10",
            "hostname": "local-pc",
            "services": ["SMB (445)", "RPC (135)", "NetBIOS (139)", "VMRDP (2179)"]
        },
        {
            "ip": "192.168.1.1",
            "hostname": "router.local",
            "services": ["HTTP (80)", "HTTPS (443)", "UniFi Controller (8443)", "UniFi Inform (8080)"]
        },
        {
            "ip": "192.168.1.50",
            "hostname": "camera.local",
            "services": ["HTTP (80)", "IPCam Web Interface"]
        },
        {
            "ip": "192.168.1.100",
            "hostname": "Unknown",
            "services": ["HTTP (80)", "HTTPS (443)"]
        },
    ]
    
    for target in targets:
        check_target(target)
    
    print(f"\n{'='*60}")
    print("[*] Recommendations:")
    print("    1. Check 192.168.1.1 for CVE-2025-52665 (UniFi RCE)")
    print("    2. Check 192.168.1.10 for CVE-2025-33073 (SMB Priv Esc)")
    print("    3. Check 192.168.1.50 for CVE-2025-23123 (UniFi Protect Camera RCE)")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
