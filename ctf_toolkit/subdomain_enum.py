#!/usr/bin/env python3
"""
Subdomain Enumerator - Discover subdomains via DNS lookups
"""
import argparse
import socket
import concurrent.futures
from typing import List, Set

# Common subdomain wordlist
COMMON_SUBDOMAINS = [
    "www", "mail", "ftp", "localhost", "webmail", "smtp", "pop", "ns1", "webdisk",
    "ns2", "cpanel", "whm", "autodiscover", "autoconfig", "m", "imap", "test",
    "ns", "blog", "pop3", "dev", "www2", "admin", "forum", "news", "vpn",
    "ns3", "mail2", "new", "mysql", "old", "lists", "support", "mobile", "mx",
    "static", "docs", "beta", "shop", "sql", "secure", "demo", "cp", "calendar",
    "wiki", "web", "media", "email", "images", "img", "www1", "intranet",
    "portal", "video", "sip", "dns2", "api", "cdn", "stats", "dns1", "ns4",
    "www3", "dns", "search", "staging", "server", "mx1", "chat", "wap", "my",
    "svn", "mail1", "sites", "proxy", "ads", "host", "crm", "cms", "backup",
    "mx2", "lyncdiscover", "info", "apps", "download", "remote", "db", "forums",
    "store", "relay", "files", "newsletter", "app", "live", "owa", "en", "start",
    "sms", "office", "exchange", "ipv4", "prod", "production", "git", "stage"
]

def resolve_subdomain(subdomain: str, domain: str) -> tuple:
    """Try to resolve a subdomain"""
    full_domain = f"{subdomain}.{domain}"
    try:
        ip = socket.gethostbyname(full_domain)
        return (full_domain, ip)
    except socket.gaierror:
        return None

def enumerate_subdomains(domain: str, wordlist: List[str], threads: int = 10) -> Set[tuple]:
    """Enumerate subdomains using threading"""
    found = set()
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as executor:
        futures = {executor.submit(resolve_subdomain, sub, domain): sub 
                  for sub in wordlist}
        
        completed = 0
        total = len(wordlist)
        
        for future in concurrent.futures.as_completed(futures):
            completed += 1
            if completed % 10 == 0:
                print(f"[>] Progress: {completed}/{total} ({len(found)} found)", end='\r')
            
            result = future.result()
            if result:
                found.add(result)
                print(f"\n[+] Found: {result[0]} -> {result[1]}")
    
    return found

def main():
    parser = argparse.ArgumentParser(description="Subdomain Enumerator")
    parser.add_argument("domain", help="Target domain (e.g., example.com)")
    parser.add_argument("--wordlist", help="Custom wordlist file (one subdomain per line)")
    parser.add_argument("--threads", type=int, default=10, help="Number of threads (default: 10)")
    
    args = parser.parse_args()
    
    # Load wordlist
    if args.wordlist:
        try:
            with open(args.wordlist, 'r') as f:
                wordlist = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print(f"[!] Wordlist file not found: {args.wordlist}")
            return
    else:
        wordlist = COMMON_SUBDOMAINS
    
    print(f"[*] Subdomain Enumeration for: {args.domain}")
    print(f"[*] Using {len(wordlist)} subdomains with {args.threads} threads")
    print(f"[*] Starting enumeration...\n")
    
    results = enumerate_subdomains(args.domain, wordlist, args.threads)
    
    print(f"\n\n[*] Enumeration complete!")
    print(f"[+] Found {len(results)} subdomains:\n")
    
    # Sort and display results
    for subdomain, ip in sorted(results):
        print(f"    {subdomain:<40} -> {ip}")
    
    # Save results
    output_file = f"subdomains_{args.domain}.txt"
    with open(output_file, 'w') as f:
        for subdomain, ip in sorted(results):
            f.write(f"{subdomain},{ip}\n")
    
    print(f"\n[*] Results saved to: {output_file}")

if __name__ == "__main__":
    main()
