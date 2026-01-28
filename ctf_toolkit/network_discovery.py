import ipaddress
import subprocess
import concurrent.futures
import argparse
import sys
import os

def ping_host(ip):
    # Windows ping: -n 1 (count), -w 200 (timeout in ms)
    # Using a short timeout to speed up scanning empty IPs
    cmd = ['ping', '-n', '1', '-w', '200', str(ip)]
    
    # Suppress output
    try:
        if subprocess.call(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) == 0:
            return str(ip)
    except Exception:
        pass
    return None

def scan_network(network, max_threads=50):
    print(f"[*] Starting ping sweep on {network} with {max_threads} threads...")
    
    try:
        net = ipaddress.ip_network(network, strict=False)
    except ValueError as e:
        print(f"[!] Invalid network: {e}")
        return

    hosts = list(net.hosts())
    active_hosts = []
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_threads) as executor:
        future_to_ip = {executor.submit(ping_host, ip): ip for ip in hosts}
        
        completed = 0
        total = len(hosts)
        
        for future in concurrent.futures.as_completed(future_to_ip):
            completed += 1
            ip = future_to_ip[future]
            if completed % 20 == 0:
                print(f"[>] Progress: {completed}/{total}", end='\r')
                
            result = future.result()
            if result:
                print(f"[+] Host found: {result}          ")
                active_hosts.append(result)

    print(f"\n[*] Scan complete. Found {len(active_hosts)} active hosts.")
    return active_hosts

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple Threaded Ping Sweep")
    parser.add_argument("network", help="Network CIDR (e.g., 192.168.1.0/24)")
    parser.add_argument("--threads", type=int, default=50, help="Number of threads")
    
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)
        
    args = parser.parse_args()
    scan_network(args.network, args.threads)
