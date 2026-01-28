#!/usr/bin/env python3
import base64
import urllib.parse
import codecs
import argparse
import sys

def handle_base64(data, mode):
    if mode == 'enc':
        return base64.b64encode(data.encode()).decode()
    else:
        return base64.b64decode(data).decode(errors='replace')

def handle_url(data, mode):
    if mode == 'enc':
        return urllib.parse.quote(data)
    else:
        return urllib.parse.unquote(data)

def handle_hex(data, mode):
    if mode == 'enc':
        return data.encode().hex()
    else:
        return bytes.fromhex(data).decode(errors='replace')

def handle_rot13(data):
    return codecs.decode(data, 'rot_13')

def main():
    parser = argparse.ArgumentParser(description="CTF Decoder Ring")
    parser.add_argument("data", nargs='?', help="Data to process (or use stdin)")
    parser.add_argument("--b64enc", action="store_true", help="Base64 Encode")
    parser.add_argument("--b64dec", action="store_true", help="Base64 Decode")
    parser.add_argument("--urlenc", action="store_true", help="URL Encode")
    parser.add_argument("--urldec", action="store_true", help="URL Decode")
    parser.add_argument("--hexenc", action="store_true", help="Hex Encode")
    parser.add_argument("--hexdec", action="store_true", help="Hex Decode")
    parser.add_argument("--rot13", action="store_true", help="Rot13")
    
    args = parser.parse_args()

    # Get data from argument or stdin
    if args.data:
        data = args.data
    else:
        if not sys.stdin.isatty():
            data = sys.stdin.read().strip()
        else:
            print("Please provide data as argument or pipe via stdin.")
            return

    result = None
    if args.b64enc:
        result = handle_base64(data, 'enc')
    elif args.b64dec:
        result = handle_base64(data, 'dec')
    elif args.urlenc:
        result = handle_url(data, 'enc')
    elif args.urldec:
        result = handle_url(data, 'dec')
    elif args.hexenc:
        result = handle_hex(data, 'enc')
    elif args.hexdec:
        result = handle_hex(data, 'dec')
    elif args.rot13:
        result = handle_rot13(data)
    
    if result is not None:
        print(result)
    else:
        print("No operation specified.")

if __name__ == "__main__":
    main()
