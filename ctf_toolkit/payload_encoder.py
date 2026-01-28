#!/usr/bin/env python3
"""
Payload Encoder - Encode payloads to bypass WAF/filters
"""
import argparse
import base64
import urllib.parse
import binascii

def double_url_encode(payload: str) -> str:
    """Double URL encoding"""
    return urllib.parse.quote(urllib.parse.quote(payload))

def unicode_encode(payload: str) -> str:
    """Unicode encoding"""
    return ''.join(f'\\u{ord(c):04x}' for c in payload)

def hex_encode(payload: str) -> str:
    """Hex encoding with 0x prefix"""
    return ''.join(f'\\x{ord(c):02x}' for c in payload)

def html_entity_encode(payload: str) -> str:
    """HTML entity encoding"""
    return ''.join(f'&#{ord(c)};' for c in payload)

def base64_encode(payload: str) -> str:
    """Base64 encoding"""
    return base64.b64encode(payload.encode()).decode()

def mixed_case(payload: str) -> str:
    """Alternate uppercase/lowercase"""
    result = []
    for i, c in enumerate(payload):
        if i % 2 == 0:
            result.append(c.lower())
        else:
            result.append(c.upper())
    return ''.join(result)

def comment_obfuscation(payload: str) -> str:
    """Add SQL-style comments between characters"""
    return '/**/'.join(payload)

def concat_encode(payload: str) -> str:
    """SQL CONCAT encoding"""
    chars = "','".join([f"CHAR({ord(c)})" for c in payload])
    return f"CONCAT('{chars}')"

def powershell_encode(payload: str) -> str:
    """PowerShell Base64 encoding (UTF-16LE)"""
    utf16_bytes = payload.encode('utf-16le')
    return base64.b64encode(utf16_bytes).decode()

def null_byte_injection(payload: str) -> str:
    """Null byte injection"""
    return '%00'.join(payload)

ENCODERS = {
    'double_url': ('Double URL Encode', double_url_encode),
    'unicode': ('Unicode Escape', unicode_encode),
    'hex': ('Hex Escape', hex_encode),
    'html': ('HTML Entity', html_entity_encode),
    'base64': ('Base64', base64_encode),
    'mixedcase': ('Mixed Case', mixed_case),
    'comment': ('SQL Comment Obfuscation', comment_obfuscation),
    'concat': ('SQL CONCAT', concat_encode),
    'powershell': ('PowerShell Base64', powershell_encode),
    'null': ('Null Byte Injection', null_byte_injection)
}

def main():
    parser = argparse.ArgumentParser(description="Payload Encoder for WAF Bypass")
    parser.add_argument("payload", help="Payload to encode")
    parser.add_argument("--type", choices=list(ENCODERS.keys()) + ['all'], 
                       default='all', help="Encoding type")
    parser.add_argument("--chain", action="store_true", 
                       help="Chain multiple encodings (base64 -> url -> hex)")
    
    args = parser.parse_args()
    
    print("[*] Payload Encoder - WAF/Filter Bypass")
    print(f"[*] Original: {args.payload}\n")
    
    if args.chain:
        # Chain encodings
        result = args.payload
        result = base64_encode(result)
        result = urllib.parse.quote(result)
        result = hex_encode(result)
        print(f"[+] Chained (Base64 -> URL -> Hex):")
        print(f"    {result}\n")
    elif args.type == 'all':
        # Show all encodings
        for key, (name, func) in ENCODERS.items():
            try:
                encoded = func(args.payload)
                print(f"[+] {name}:")
                print(f"    {encoded}\n")
            except Exception as e:
                print(f"[-] {name}: Error - {e}\n")
    else:
        # Single encoding
        name, func = ENCODERS[args.type]
        try:
            encoded = func(args.payload)
            print(f"[+] {name}:")
            print(f"    {encoded}")
        except Exception as e:
            print(f"[-] Error: {e}")

if __name__ == "__main__":
    main()
