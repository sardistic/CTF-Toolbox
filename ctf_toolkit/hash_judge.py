#!/usr/bin/env python3
import sys
import re
import argparse

def judge_hash(hash_str):
    hash_str = hash_str.strip()
    length = len(hash_str)
    
    print(f"[*] Analyzing hash: {hash_str}")
    print(f"[*] Length: {length}")
    
    candidates = []

    # Hex-only checks
    if re.fullmatch(r"^[a-fA-F0-9]+$", hash_str):
        if length == 32:
            candidates.append(("MD5 / NTLM", "MD5: 0 | NTLM: 1000"))
        elif length == 40:
            candidates.append(("SHA1", "100"))
        elif length == 64:
            candidates.append(("SHA-256", "1400"))
        elif length == 96:
            candidates.append(("SHA-384", "10800"))
        elif length == 128:
            candidates.append(("SHA-512", "1700"))
    
    # Prefix checks (Bcrypt, etc)
    if hash_str.startswith("$2a$") or hash_str.startswith("$2y$") or hash_str.startswith("$2b$"):
        candidates.append(("Bcrypt", "3200"))
    
    if hash_str.startswith("$1$"):
        candidates.append(("MD5 Crypt (Unix)", "500"))
        
    if hash_str.startswith("$6$"):
        candidates.append(("SHA-512 Crypt (Unix)", "1800"))
        
    if not candidates:
        print("[-] Unknown or unsupported hash format.")
        return

    print("\n[+] Potential Types:")
    for algo, mode in candidates:
        print(f"  - {algo}")
        print(f"    Hashcat Mode: {mode}")

def main():
    parser = argparse.ArgumentParser(description="Simple Hash Identifier")
    parser.add_argument("hash", nargs="?", help="Hash string")
    args = parser.parse_args()

    if args.hash:
        judge_hash(args.hash)
    else:
        # Check stdin
        if not sys.stdin.isatty():
            judge_hash(sys.stdin.read().strip())
        else:
            print("Usage: python hash_judge.py <HASH>")

if __name__ == "__main__":
    main()
