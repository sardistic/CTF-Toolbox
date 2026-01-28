#!/usr/bin/env python3
import sys
import subprocess
import os
import argparse

def find_nmap():
    # Check if nmap is in PATH
    import shutil
    if shutil.which("nmap"):
        return "nmap"
    
    # Check common Windows install location
    win_path = r"C:\Program Files (x86)\Nmap\nmap.exe"
    if os.path.exists(win_path):
        return win_path
        
    return "nmap"

def run_scan(target, scan_type, output_dir):
    nmap_bin = find_nmap()
    print(f"[*] Starting {scan_type} scan on {target} using {nmap_bin}...")
    
    if scan_type == "quick":
        # Fast scan of top 1000 ports
        cmd = [nmap_bin, "-sC", "-sV", "-oN", os.path.join(output_dir, "quick_scan.txt"), target]
    elif scan_type == "full":
        # Full port scan
        cmd = [nmap_bin, "-p-", "--min-rate", "1000", "-oN", os.path.join(output_dir, "full_scan.txt"), target]
    elif scan_type == "udp":
        # Top 100 UDP ports
        cmd = [nmap_bin, "-sU", "--top-ports", "100", "-oN", os.path.join(output_dir, "udp_scan.txt"), target]
    else:
        print(f"[!] Unknown scan type: {scan_type}")
        return

    try:
        subprocess.run(cmd, check=True)
        print(f"[+] {scan_type} scan completed.")
    except subprocess.CalledProcessError as e:
        print(f"[!] Error running scan: {e}")
    except FileNotFoundError:
        print("[!] nmap not found. Please install nmap and add it to your PATH.")

def main():
    parser = argparse.ArgumentParser(description="CTF Enumeration Wrapper")
    parser.add_argument("target", help="Target IP address")
    parser.add_argument("--type", choices=["quick", "full", "udp", "all"], default="quick", help="Scan type")
    
    args = parser.parse_args()
    
    output_dir = f"scans_{args.target}"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    if args.type == "all":
        run_scan(args.target, "quick", output_dir)
        run_scan(args.target, "full", output_dir)
        run_scan(args.target, "udp", output_dir)
    else:
        run_scan(args.target, args.type, output_dir)

if __name__ == "__main__":
    main()
