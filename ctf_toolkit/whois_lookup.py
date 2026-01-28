#!/usr/bin/env python3
"""
WHOIS Lookup - Domain information gathering
"""
import socket
import argparse
import sys

WHOIS_SERVERS = {
    'com': 'whois.verisign-grs.com',
    'net': 'whois.verisign-grs.com',
    'org': 'whois.pir.org',
    'info': 'whois.afilias.net',
    'biz': 'whois.biz',
    'us': 'whois.nic.us',
    'uk': 'whois.nic.uk',
    'ca': 'whois.cira.ca',
    'de': 'whois.denic.de',
    'fr': 'whois.nic.fr',
    'io': 'whois.nic.io',
    'me': 'whois.nic.me',
    'tv': 'whois.nic.tv',
    'co': 'whois.nic.co',
    'default': 'whois.iana.org'
}

def get_whois_server(domain):
    """Determine the appropriate WHOIS server"""
    tld = domain.split('.')[-1].lower()
    return WHOIS_SERVERS.get(tld, WHOIS_SERVERS['default'])

def whois_query(domain, server=None, port=43):
    """Perform WHOIS lookup"""
    
    if not server:
        server = get_whois_server(domain)
    
    try:
        # Create socket
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(10)
        
        # Connect to WHOIS server
        s.connect((server, port))
        
        # Send query
        s.send(f"{domain}\r\n".encode())
        
        # Receive response
        response = b""
        while True:
            data = s.recv(4096)
            if not data:
                break
            response += data
        
        s.close()
        
        return response.decode('utf-8', errors='ignore')
    
    except Exception as e:
        return f"Error: {e}"

def parse_whois_data(whois_text):
    """Parse and highlight important WHOIS information"""
    
    important_fields = {
        'Domain Name': [],
        'Registrar': [],
        'Creation Date': [],
        'Expiration Date': [],
        'Updated Date': [],
        'Name Server': [],
        'Status': [],
        'Registrant': [],
        'Admin': [],
        'Tech': [],
        'Registrant Email': [],
        'Admin Email': [],
        'Tech Email': []
    }
    
    lines = whois_text.split('\n')
    
    for line in lines:
        line = line.strip()
        if ':' in line:
            key, value = line.split(':', 1)
            key = key.strip()
            value = value.strip()
            
            for field in important_fields:
                if field.lower() in key.lower():
                    if value and value not in important_fields[field]:
                        important_fields[field].append(value)
    
    return important_fields

def main():
    parser = argparse.ArgumentParser(description="WHOIS Lookup Tool")
    parser.add_argument("domain", help="Domain to lookup")
    parser.add_argument("--server", help="Specific WHOIS server to use")
    parser.add_argument("--raw", action="store_true", help="Show raw WHOIS output")
    
    args = parser.parse_args()
    
    # Remove protocol if present
    domain = args.domain.replace('http://', '').replace('https://', '').split('/')[0]
    
    print("=" * 80)
    print(f"WHOIS Lookup: {domain}")
    print("=" * 80)
    
    # Determine server
    server = args.server if args.server else get_whois_server(domain)
    print(f"[*] Querying WHOIS server: {server}\n")
    
    # Perform lookup
    whois_data = whois_query(domain, server)
    
    if args.raw:
        # Show raw output
        print(whois_data)
    else:
        # Parse and display nicely
        parsed = parse_whois_data(whois_data)
        
        print("\n[+] Key Information:\n")
        
        for field, values in parsed.items():
            if values:
                print(f"{field}:")
                for value in values:
                    print(f"  {value}")
                print()
        
        # Show full raw output at the end
        print("\n" + "=" * 80)
        print("Full WHOIS Output:")
        print("=" * 80)
        print(whois_data)

if __name__ == "__main__":
    main()
