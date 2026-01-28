#!/usr/bin/env python3
import socket
import argparse
from datetime import datetime
import sys

def scan_port(target, port, timeout=1):
    """Scan a single port"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((target, port))
        sock.close()
        return result == 0
    except socket.gaierror:
        print(f"[-] Hostname {target} could not be resolved")
        sys.exit(1)
    except socket.error:
        return False

def get_service_name(port):
    """Get common service names for ports"""
    common_ports = {
        21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
        53: "DNS", 80: "HTTP", 110: "POP3", 143: "IMAP",
        443: "HTTPS", 445: "SMB", 3306: "MySQL", 3389: "RDP",
        5432: "PostgreSQL", 5900: "VNC", 8080: "HTTP-Proxy",
        8443: "HTTPS-Alt", 27017: "MongoDB"
    }
    return common_ports.get(port, "Unknown")

def main():
    parser = argparse.ArgumentParser(description="Simple Port Scanner")
    parser.add_argument("target", help="Target IP or hostname")
    parser.add_argument("--ports", default="1-1000", help="Port range (e.g., 1-1000 or 80,443,8080)")
    parser.add_argument("--timeout", type=float, default=1, help="Connection timeout (default: 1s)")
    
    args = parser.parse_args()
    
    # Parse port range
    ports = []
    if ',' in args.ports:
        ports = [int(p) for p in args.ports.split(',')]
    elif '-' in args.ports:
        start, end = args.ports.split('-')
        ports = range(int(start), int(end) + 1)
    else:
        ports = [int(args.ports)]
    
    print(f"[*] Starting scan on {args.target}")
    print(f"[*] Time started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"[*] Scanning {len(list(ports))} ports...\n")
    
    open_ports = []
    for port in ports:
        if scan_port(args.target, port, args.timeout):
            service = get_service_name(port)
            print(f"[+] Port {port}/tcp\tOPEN\t({service})")
            open_ports.append(port)
    
    print(f"\n[*] Scan completed!")
    print(f"[*] Found {len(open_ports)} open port(s)")
    
    if open_ports:
        print(f"\n[*] Nmap follow-up command:")
        ports_str = ','.join(map(str, open_ports))
        print(f"nmap -sV -sC -p {ports_str} {args.target}")

if __name__ == "__main__":
    main()
