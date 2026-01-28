#!/usr/bin/env python3
"""
CTF Toolkit Web Interface
A modern web-based command center for your pentesting tools
"""
from flask import Flask, render_template, request, jsonify
import subprocess
import os
import json
from datetime import datetime

app = Flask(__name__)

# Tool definitions
TOOLS = {
    "network_discovery": {
        "name": "Network Discovery",
        "description": "Fast multi-threaded ping sweep to discover live hosts",
        "script": "network_discovery.py",
        "params": [
            {"name": "network", "type": "text", "placeholder": "192.168.1.0/24", "required": True},
            {"name": "threads", "type": "number", "placeholder": "50", "required": False}
        ],
        "category": "discovery"
    },
    "port_scanner": {
        "name": "Port Scanner",
        "description": "Scan target hosts for open TCP ports",
        "script": "port_scanner.py",
        "params": [
            {"name": "target", "type": "text", "placeholder": "192.168.1.1", "required": True},
            {"name": "ports", "type": "text", "placeholder": "1-1000", "required": False},
            {"name": "timeout", "type": "number", "placeholder": "1", "required": False}
        ],
        "category": "discovery"
    },
    "enum_wrapper": {
        "name": "Nmap Enumeration",
        "description": "Automated nmap scans with organized output",
        "script": "enum_wrapper.py",
        "params": [
            {"name": "target", "type": "text", "placeholder": "192.168.1.1", "required": True},
            {"name": "type", "type": "select", "options": ["quick", "full", "udp", "all"], "required": False}
        ],
        "category": "enumeration"
    },
    "web_recon": {
        "name": "Web Reconnaissance",
        "description": "HTTP header analysis and CMS fingerprinting",
        "script": "web_recon.py",
        "params": [
            {"name": "url", "type": "text", "placeholder": "http://example.com", "required": True}
        ],
        "category": "enumeration"
    },
    "decoder_ring": {
        "name": "Decoder Ring",
        "description": "Encode/decode Base64, URL, Hex, ROT13",
        "script": "decoder_ring.py",
        "params": [
            {"name": "data", "type": "textarea", "placeholder": "Enter data to encode/decode", "required": True},
            {"name": "operation", "type": "select", "options": ["b64enc", "b64dec", "urlenc", "urldec", "hexenc", "hexdec", "rot13"], "required": True}
        ],
        "category": "crypto"
    },
    "hash_judge": {
        "name": "Hash Identifier",
        "description": "Identify hash types and get hashcat modes",
        "script": "hash_judge.py",
        "params": [
            {"name": "hash", "type": "text", "placeholder": "5f4dcc3b5aa765d61d8327deb882cf99", "required": True}
        ],
        "category": "crypto"
    },
    "reverse_shell_gen": {
        "name": "Reverse Shell Generator",
        "description": "Generate reverse shell payloads for multiple languages",
        "script": "reverse_shell_gen.py",
        "params": [
            {"name": "ip", "type": "text", "placeholder": "192.168.1.100", "required": True},
            {"name": "port", "type": "text", "placeholder": "4444", "required": True},
            {"name": "type", "type": "select", "options": ["all", "bash", "nc", "python", "php", "powershell", "perl", "ruby"], "required": False},
            {"name": "urlencode", "type": "checkbox", "label": "URL Encode", "required": False}
        ],
        "category": "exploitation"
    },
    "file_transfer_helper": {
        "name": "File Transfer Helper",
        "description": "Generate file transfer commands for Linux/Windows",
        "script": "file_transfer_helper.py",
        "params": [
            {"name": "ip", "type": "text", "placeholder": "192.168.1.100", "required": True},
            {"name": "filename", "type": "text", "placeholder": "exploit.exe", "required": True},
            {"name": "port", "type": "text", "placeholder": "8000", "required": False}
        ],
        "category": "exploitation"
    },
    "tunnel_builder": {
        "name": "SSH Tunnel Builder",
        "description": "Generate SSH tunneling commands",
        "script": "tunnel_builder.py",
        "params": [
            {"name": "type", "type": "select", "options": ["local", "remote", "dynamic"], "required": True},
            {"name": "host", "type": "text", "placeholder": "192.168.1.1", "required": True},
            {"name": "port", "type": "text", "placeholder": "8080", "required": True}
        ],
        "category": "exploitation"
    },
    "cve_checker": {
        "name": "CVE Checker",
        "description": "Check services against CISA KEV catalog",
        "script": "cve_checker.py",
        "params": [
            {"name": "search", "type": "text", "placeholder": "unifi smb (leave empty for default)", "required": False}
        ],
        "category": "vuln_assessment"
    },
    "unifi_cve_checker": {
        "name": "UniFi CVE Checker",
        "description": "Test UniFi devices for CVE-2025-52665",
        "script": "unifi_cve_checker.py",
        "params": [
            {"name": "target", "type": "text", "placeholder": "192.168.1.1", "required": True},
            {"name": "port", "type": "text", "placeholder": "443", "required": False}
        ],
        "category": "vuln_assessment"
    },
    "subdomain_enum": {
        "name": "Subdomain Enumerator",
        "description": "Discover subdomains via DNS lookups",
        "script": "subdomain_enum.py",
        "params": [
            {"name": "domain", "type": "text", "placeholder": "example.com", "required": True},
            {"name": "threads", "type": "number", "placeholder": "10", "required": False}
        ],
        "category": "enumeration"
    },
    "payload_encoder": {
        "name": "Payload Encoder",
        "description": "Encode payloads to bypass WAF/filters",
        "script": "payload_encoder.py",
        "params": [
            {"name": "payload", "type": "textarea", "placeholder": "Enter payload to encode", "required": True},
            {"name": "type", "type": "select", "options": ["all", "double_url", "unicode", "hex", "html", "base64", "mixedcase", "comment", "concat", "powershell", "null"], "required": False},
            {"name": "chain", "type": "checkbox", "label": "Chain Encodings", "required": False}
        ],
        "category": "exploitation"
    },
    "sqli_tester": {
        "name": "SQL Injection Tester",
        "description": "Test URLs for SQL injection vulnerabilities",
        "script": "sqli_tester.py",
        "params": [
            {"name": "url", "type": "text", "placeholder": "http://site.com/page?id=1", "required": True},
            {"name": "param", "type": "text", "placeholder": "id (auto-detect if empty)", "required": False}
        ],
        "category": "vuln_assessment"
    },
    "lfi_scanner": {
        "name": "LFI Scanner",
        "description": "Test for Local File Inclusion vulnerabilities",
        "script": "lfi_scanner.py",
        "params": [
            {"name": "url", "type": "text", "placeholder": "http://site.com/page?file=index.php", "required": True},
            {"name": "param", "type": "text", "placeholder": "file (auto-detect if empty)", "required": False},
            {"name": "os", "type": "select", "options": ["all", "linux", "windows"], "required": False}
        ],
        "category": "vuln_assessment"
    },
    "jwt_cracker": {
        "name": "JWT Analyzer",
        "description": "Analyze and crack JWT tokens",
        "script": "jwt_cracker.py",
        "params": [
            {"name": "token", "type": "textarea", "placeholder": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...", "required": True},
            {"name": "crack", "type": "checkbox", "label": "Attempt to Crack", "required": False},
            {"name": "secret", "type": "text", "placeholder": "Known secret (for forging)", "required": False},
            {"name": "forge", "type": "text", "placeholder": "{\"admin\":true} (JSON payload)", "required": False}
        ],
        "category": "crypto"
    },
    "dir_bruteforce": {
        "name": "Directory Bruteforcer",
        "description": "Find hidden directories and files (like dirb/gobuster)",
        "script": "dir_bruteforce.py",
        "params": [
            {"name": "url", "type": "text", "placeholder": "http://example.com", "required": True},
            {"name": "threads", "type": "number", "placeholder": "10", "required": False},
            {"name": "extensions", "type": "text", "placeholder": ".php,.html (comma-separated)", "required": False}
        ],
        "category": "enumeration"
    },
    "xss_scanner": {
        "name": "XSS Scanner",
        "description": "Cross-Site Scripting vulnerability detector",
        "script": "xss_scanner.py",
        "params": [
            {"name": "url", "type": "text", "placeholder": "http://site.com/search?q=test", "required": True},
            {"name": "params", "type": "text", "placeholder": "q,search (comma-separated, or leave empty for all)", "required": False}
        ],
        "category": "vuln_assessment"
    },
    "whois_lookup": {
        "name": "WHOIS Lookup",
        "description": "Domain information gathering and registration details",
        "script": "whois_lookup.py",
        "params": [
            {"name": "domain", "type": "text", "placeholder": "example.com", "required": True},
            {"name": "raw", "type": "checkbox", "label": "Show Raw Output", "required": False}
        ],
        "category": "discovery"
    },
    "header_checker": {
        "name": "Security Headers Checker",
        "description": "Analyze HTTP security headers and get security score",
        "script": "header_checker.py",
        "params": [
            {"name": "url", "type": "text", "placeholder": "https://example.com", "required": True}
        ],
        "category": "vuln_assessment"
    },
    "wp_scanner": {
        "name": "WordPress Scanner",
        "description": "Enumerate WordPress users, plugins, themes (like wpscan)",
        "script": "wp_scanner.py",
        "params": [
            {"name": "url", "type": "text", "placeholder": "https://wordpress-site.com", "required": True},
            {"name": "enumerate", "type": "select", "options": ["all", "users", "plugins", "themes"], "required": False}
        ],
        "category": "enumeration"
    }
}

@app.route('/')
def index():
    return render_template('index.html', tools=TOOLS)

@app.route('/execute', methods=['POST'])
def execute_tool():
    data = request.json
    tool_id = data.get('tool_id')
    params = data.get('params', {})
    
    if tool_id not in TOOLS:
        return jsonify({'success': False, 'error': 'Tool not found'}), 404
    
    tool = TOOLS[tool_id]
    script_path = os.path.join(os.path.dirname(__file__), tool['script'])
    
    # Build command
    cmd = ['python', script_path]
    
    # Add parameters based on tool configuration
    for param_def in tool['params']:
        param_name = param_def['name']
        param_value = params.get(param_name)
        
        if param_value:
            if param_def['type'] == 'checkbox':
                if param_value:
                    cmd.append(f"--{param_name}")
            elif param_def['type'] == 'select' and param_name == 'operation':
                # Special handling for decoder_ring operations
                cmd.append(f"--{param_value}")
            elif param_name in ['type', 'os', 'enumerate'] and param_value:
                cmd.extend(['--' + param_name, param_value])
            elif param_name == 'search' and param_value:
                cmd.extend(['--search'] + param_value.split())
            elif param_name in ['crack', 'chain', 'raw']:
                # Already handled as checkbox
                pass
            elif param_name in ['secret', 'forge', 'param', 'params', 'extensions']:
                cmd.extend(['--' + param_name, str(param_value)])
            else:
                cmd.append(str(param_value))


    
    try:
        # Execute the command
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=60,
            cwd=os.path.dirname(__file__)
        )
        
        output = result.stdout + result.stderr
        
        return jsonify({
            'success': True,
            'output': output,
            'return_code': result.returncode,
            'command': ' '.join(cmd),
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
    
    except subprocess.TimeoutExpired:
        return jsonify({
            'success': False,
            'error': 'Command timed out after 60 seconds'
        }), 408
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/tools')
def get_tools():
    return jsonify(TOOLS)

if __name__ == '__main__':
    print("=" * 60)
    print("CTF Toolkit Web Interface")
    print("=" * 60)
    print("Starting server on http://localhost:5000")
    print("Press Ctrl+C to stop")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)
