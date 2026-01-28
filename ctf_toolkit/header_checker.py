#!/usr/bin/env python3
"""
Security Headers Checker - Analyze HTTP security headers
"""
import requests
import argparse

# Disable SSL warnings
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Security headers to check
SECURITY_HEADERS = {
    'Strict-Transport-Security': {
        'description': 'HTTP Strict Transport Security (HSTS)',
        'recommendation': 'max-age=31536000; includeSubDomains; preload',
        'severity': 'high'
    },
    'Content-Security-Policy': {
        'description': 'Content Security Policy (CSP)',
        'recommendation': 'Define strict CSP policy',
        'severity': 'high'
    },
    'X-Frame-Options': {
        'description': 'Clickjacking protection',
        'recommendation': 'DENY or SAMEORIGIN',
        'severity': 'medium'
    },
    'X-Content-Type-Options': {
        'description': 'MIME type sniffing protection',
        'recommendation': 'nosniff',
        'severity': 'medium'
    },
    'X-XSS-Protection': {
        'description': 'XSS filter (legacy)',
        'recommendation': '1; mode=block',
        'severity': 'low'
    },
    'Referrer-Policy': {
        'description': 'Referrer information control',
        'recommendation': 'no-referrer or strict-origin-when-cross-origin',
        'severity': 'medium'
    },
    'Permissions-Policy': {
        'description': 'Feature policy',
        'recommendation': 'Restrict permissions as needed',
        'severity': 'low'
    }
}

# Information disclosure headers
INFO_HEADERS = [
    'Server', 'X-Powered-By', 'X-AspNet-Version', 'X-AspNetMvc-Version',
    'X-Generator', 'X-Drupal-Cache', 'X-CF-Powered-By'
]

def check_security_headers(url):
    """Check security headers of a URL"""
    
    try:
        response = requests.get(url, timeout=10, verify=False, allow_redirects=True)
        headers = response.headers
        
        print(f"[*] URL: {response.url}")
        print(f"[*] Status Code: {response.status_code}\n")
        
        # Check security headers
        print("=" * 80)
        print("SECURITY HEADERS")
        print("=" * 80)
        
        missing = []
        present = []
        
        for header, info in SECURITY_HEADERS.items():
            if header in headers:
                present.append(header)
                color = '\033[92m'  # Green
                status = '✓ PRESENT'
                print(f"{color}[{status}]\033[0m {header}")
                print(f"  Value: {headers[header]}")
                print(f"  Description: {info['description']}")
                print()
            else:
                missing.append((header, info))
        
        if missing:
            print("\n" + "=" * 80)
            print("MISSING SECURITY HEADERS")
            print("=" * 80)
            
            for header, info in missing:
                severity_colors = {
                    'high': '\033[91m',    # Red
                    'medium': '\033[93m',  # Yellow
                    'low': '\033[94m'      # Blue
                }
                color = severity_colors.get(info['severity'], '')
                print(f"{color}[✗ MISSING - {info['severity'].upper()}]\033[0m {header}")
                print(f"  Description: {info['description']}")
                print(f"  Recommendation: {info['recommendation']}")
                print()
        
        # Check information disclosure headers
        print("\n" + "=" * 80)
        print("INFORMATION DISCLOSURE")
        print("=" * 80)
        
        info_found = []
        for header in INFO_HEADERS:
            if header in headers:
                info_found.append((header, headers[header]))
        
        if info_found:
            print("\033[93m[!] Server is leaking information:\033[0m\n")
            for header, value in info_found:
                print(f"  {header}: {value}")
        else:
            print("\033[92m[✓] No obvious information disclosure headers found\033[0m")
        
        # Calculate security score
        print("\n" + "=" * 80)
        print("SECURITY SCORE")
        print("=" * 80)
        
        total_headers = len(SECURITY_HEADERS)
        present_count = len(present)
        score = (present_count / total_headers) * 100
        
        # Deduct points for info disclosure
        info_penalty = len(info_found) * 5
        score = max(0, score - info_penalty)
        
        if score >= 80:
            color = '\033[92m'  # Green
            grade = 'A'
        elif score >= 60:
            color = '\033[93m'  # Yellow
            grade = 'B'
        elif score >= 40:
            color = '\033[93m'  # Yellow
            grade = 'C'
        else:
            color = '\033[91m'  # Red
            grade = 'F'
        
        print(f"\n{color}Security Score: {score:.1f}/100 (Grade: {grade})\033[0m")
        print(f"Headers Present: {present_count}/{total_headers}")
        print(f"Information Disclosure: {len(info_found)} header(s)")
        
        # Recommendations
        print("\n" + "=" * 80)
        print("RECOMMENDATIONS")
        print("=" * 80)
        
        if missing:
            print("\n[!] Add the following security headers:")
            for header, info in sorted(missing, key=lambda x: {'high': 0, 'medium': 1, 'low': 2}[x[1]['severity']]):
                print(f"  - {header} ({info['severity']} priority)")
        
        if info_found:
            print("\n[!] Remove or obfuscate information disclosure headers:")
            for header, _ in info_found:
                print(f"  - {header}")
        
        if score >= 80:
            print("\n\033[92m[✓] Good security posture!\033[0m")
        
        print("\n" + "=" * 80)
        
    except Exception as e:
        print(f"[!] Error: {e}")

def main():
    parser = argparse.ArgumentParser(description="HTTP Security Headers Checker")
    parser.add_argument("url", help="Target URL (e.g., https://example.com)")
    
    args = parser.parse_args()
    
    # Ensure URL has protocol
    url = args.url
    if not url.startswith('http'):
        url = 'https://' + url
    
    print("=" * 80)
    print("HTTP Security Headers Checker")
    print("=" * 80)
    print()
    
    check_security_headers(url)

if __name__ == "__main__":
    main()
