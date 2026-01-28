#!/usr/bin/env python3
import requests
import argparse
import sys
from urllib.parse import urljoin

def check_url(url):
    try:
        r = requests.get(url, timeout=5, allow_redirects=True, verify=False)
        return r
    except requests.exceptions.RequestException:
        return None

def main():
    parser = argparse.ArgumentParser(description="Basic Web Recon")
    parser.add_argument("url", help="Target URL (e.g., http://192.168.1.100)")
    args = parser.parse_args()
    
    # Disable SSL warnings
    requests.packages.urllib3.disable_warnings()

    base_url = args.url if args.url.startswith("http") else f"http://{args.url}"
    print(f"[*] Starting Web Recon on: {base_url}")
    
    # 1. Main Page Headers
    r = check_url(base_url)
    if r:
        print(f"\n[+] Status: {r.status_code}")
        print("[*] Headers of Interest:")
        for h in ["Server", "X-Powered-By", "X-Generator", "Set-Cookie"]:
            if h in r.headers:
                print(f"  - {h}: {r.headers[h]}")
    else:
        print("[-] Could not connect to target.")
        sys.exit(1)

    # 2. Common Files
    files = ["robots.txt", "sitemap.xml", ".git/", ".env", "composer.json", "package.json"]
    print(f"\n[*] Checking common files...")
    
    for f in files:
        target = urljoin(base_url + "/", f)
        r = check_url(target)
        if r and r.status_code == 200:
             print(f"[+] Found: {target} (Size: {len(r.content)})")
        elif r and r.status_code in [401, 403]:
             print(f"[!] Restricted: {target} ({r.status_code})")

    # 3. Simple Technology Checks (Naive)
    index_content = r.text.lower() if r and r.text else ""
    print(f"\n[*] Fingerprinting (Naive)...")
    if "wordpress" in index_content:
        print("  - Potential WordPress detected")
    if "joomla" in index_content:
        print("  - Potential Joomla detected")
    if "drupal" in index_content:
        print("  - Potential Drupal detected")
    if "content=\"generator\"" in index_content:
        # Extract generator logic could go here, but keeping it simple
        pass

if __name__ == "__main__":
    main()
