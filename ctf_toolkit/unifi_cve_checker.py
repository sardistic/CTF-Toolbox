#!/usr/bin/env python3
"""
unifi_cve_checker.py - Test for CVE-2025-52665 (UniFi OS Unauthenticated RCE)
This script tests the vulnerable backup API endpoint.
WARNING: Only run against systems you have authorization to test.
"""
import urllib.request
import urllib.error
import ssl
import json
import argparse
import sys

def check_cve_2025_52665(target, port=443):
    """
    Check for CVE-2025-52665: Unauthenticated RCE via backup API
    The vulnerability is in /api/ucore/backup/export endpoint
    """
    print(f"[*] Testing {target}:{port} for CVE-2025-52665...")
    
    # Create SSL context that ignores cert errors
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Test endpoints that might leak version or be vulnerable
    endpoints = [
        "/api/ucore/backup/export",
        "/api/system/info",
        "/api/users/self",
        "/proxy/network/api/s/default/stat/sysinfo",
    ]
    
    results = []
    
    for endpoint in endpoints:
        url = f"https://{target}:{port}{endpoint}"
        print(f"    [>] Testing: {endpoint}")
        
        try:
            req = urllib.request.Request(url, method='GET')
            req.add_header('User-Agent', 'Mozilla/5.0')
            req.add_header('Accept', 'application/json')
            
            with urllib.request.urlopen(req, timeout=10, context=ctx) as response:
                status = response.status
                data = response.read().decode('utf-8', errors='ignore')
                
                results.append({
                    "endpoint": endpoint,
                    "status": status,
                    "vulnerable": True if status == 200 else False,
                    "data": data[:500] if data else None
                })
                
                if status == 200:
                    print(f"        [!] ACCESSIBLE (HTTP {status})")
                    if endpoint == "/api/ucore/backup/export":
                        print(f"        [!!!] POTENTIALLY VULNERABLE TO CVE-2025-52665!")
                else:
                    print(f"        [+] Response: HTTP {status}")
                    
        except urllib.error.HTTPError as e:
            print(f"        [-] HTTP {e.code}: {e.reason}")
            results.append({
                "endpoint": endpoint,
                "status": e.code,
                "vulnerable": False,
                "data": None
            })
        except urllib.error.URLError as e:
            print(f"        [!] Connection error: {e.reason}")
        except Exception as e:
            print(f"        [!] Error: {e}")
    
    return results

def get_unifi_version(target, port=443):
    """Try to get UniFi version from various endpoints"""
    print(f"\n[*] Attempting to identify UniFi version...")
    
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    
    # Try the main page to see if version is in response
    try:
        url = f"https://{target}:{port}/"
        req = urllib.request.Request(url)
        req.add_header('User-Agent', 'Mozilla/5.0')
        
        with urllib.request.urlopen(req, timeout=10, context=ctx) as response:
            data = response.read().decode('utf-8', errors='ignore')
            
            # Look for version patterns
            import re
            version_patterns = [
                r'version["\s:]+([0-9]+\.[0-9]+\.[0-9]+)',
                r'release[:\s]+([0-9]+\.[0-9]+\.[0-9]+)',
                r'UniFi[^0-9]*([0-9]+\.[0-9]+\.[0-9]+)',
            ]
            
            for pattern in version_patterns:
                match = re.search(pattern, data, re.IGNORECASE)
                if match:
                    print(f"    [+] Found version: {match.group(1)}")
                    return match.group(1)
                    
    except Exception as e:
        print(f"    [-] Could not retrieve version: {e}")
    
    return None

def main():
    parser = argparse.ArgumentParser(description="UniFi CVE Checker")
    parser.add_argument("target", help="Target IP or hostname")
    parser.add_argument("--port", type=int, default=443, help="Target port (default: 443)")
    
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("UniFi CVE Checker - Testing for known vulnerabilities")
    print("=" * 60)
    print(f"Target: {args.target}:{args.port}")
    print()
    
    # Get version
    version = get_unifi_version(args.target, args.port)
    
    # Check for CVE-2025-52665
    print()
    results = check_cve_2025_52665(args.target, args.port)
    
    print("\n" + "=" * 60)
    print("Summary:")
    print("=" * 60)
    
    vulnerable = [r for r in results if r.get("vulnerable")]
    if vulnerable:
        print("[!!!] POTENTIAL VULNERABILITIES FOUND:")
        for v in vulnerable:
            print(f"      - {v['endpoint']} (HTTP {v['status']})")
    else:
        print("[+] No obvious vulnerabilities detected in tested endpoints")
        print("    Note: CVE-2025-52665 may require POST with specific payload")
    
    print("\n[*] Recommendations:")
    print("    1. Check if UniFi OS version < 4.1.6 (vulnerable to CVE-2025-52665)")
    print("    2. Attempt authenticated access if credentials obtained")
    print("    3. Check UniFi Protect on port 7443 for CVE-2025-23123")

if __name__ == "__main__":
    main()
