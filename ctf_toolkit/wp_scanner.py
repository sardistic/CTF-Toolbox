#!/usr/bin/env python3
"""
WordPress Scanner - Enumerate WordPress vulnerabilities (like wpscan)
"""
import requests
import argparse
import re
from urllib.parse import urljoin

# Disable SSL warnings
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Common WordPress paths
WP_PATHS = {
    'readme': 'readme.html',
    'license': 'license.txt',
    'wp_config_backup': 'wp-config.php.bak',
    'wp_config_old': 'wp-config.old',
    'xmlrpc': 'xmlrpc.php',
    'wp_login': 'wp-login.php',
    'wp_admin': 'wp-admin/',
    'wp_includes': 'wp-includes/',
    'wp_content': 'wp-content/',
    'uploads': 'wp-content/uploads/',
    'plugins': 'wp-content/plugins/',
    'themes': 'wp-content/themes/'
}

# Common vulnerable plugins (for demonstration)
KNOWN_VULNS = {
    'file-manager': ['File Manager < 6.9 - RCE', 'file-manager/readme.txt'],
    'wp-file-upload': ['WP File Upload - Arbitrary File Upload', 'wp-file-upload/readme.txt'],
    'contact-form-7': ['Contact Form 7 - Potential issues', 'contact-form-7/readme.txt'],
}

def check_path(base_url, path):
    """Check if a path exists"""
    url = urljoin(base_url, path)
    try:
        response = requests.get(url, timeout=5, verify=False, allow_redirects=False)
        if response.status_code == 200:
            return {
                'url': url,
                'status': response.status_code,
                'size': len(response.content),
                'content': response.text[:500]
            }
    except:
        pass
    return None

def detect_wordpress(base_url):
    """Detect if site is running WordPress"""
    
    indicators = [
        'wp-content',
        'wp-includes',
        'wp-admin',
        '/wp-json/',
        'wordpress'
    ]
    
    try:
        response = requests.get(base_url, timeout=10, verify=False)
        content = response.text.lower()
        
        for indicator in indicators:
            if indicator in content:
                return True
        
    except:
        pass
    
    return False

def get_wp_version(base_url):
    """Try to detect WordPress version"""
    
    # Check readme.html
    readme = check_path(base_url, 'readme.html')
    if readme:
        match = re.search(r'Version\s+([\d.]+)', readme['content'])
        if match:
            return match.group(1)
    
    # Check meta generator
    try:
        response = requests.get(base_url, timeout=5, verify=False)
        match = re.search(r'<meta name="generator" content="WordPress ([\d.]+)"', response.text)
        if match:
            return match.group(1)
    except:
        pass
    
    return None

def enumerate_users(base_url):
    """Enumerate WordPress users"""
    users = []
    
    for i in range(1, 11):  # Check first 10 user IDs
        try:
            # Try REST API
            url = urljoin(base_url, f'wp-json/wp/v2/users/{i}')
            response = requests.get(url, timeout=5, verify=False)
            
            if response.status_code == 200:
                data = response.json()
                users.append({
                    'id': data.get('id'),
                    'name': data.get('name'),
                    'slug': data.get('slug'),
                    'url': data.get('url')
                })
            
        except:
            pass
    
    return users

def enumerate_plugins(base_url):
    """Try to enumerate plugins"""
    plugins_found = []
    
    # Check common plugins
    common_plugins = [
        'akismet', 'jetpack', 'wordfence', 'yoast', 'elementor',
        'woocommerce', 'contact-form-7', 'wpforms', 'all-in-one-seo-pack',
        'google-analytics', 'wp-super-cache', 'updraftplus'
    ]
    
    print(f"[*] Enumerating plugins...")
    for plugin in common_plugins:
        path = f'wp-content/plugins/{plugin}/'
        result = check_path(base_url, path)
        if result:
            plugins_found.append(plugin)
            print(f"  [+] Found: {plugin}")
    
    return plugins_found

def enumerate_themes(base_url):
    """Try to enumerate themes"""
    themes_found = []
    
    common_themes = [
        'twentytwentyone', 'twentytwenty', 'twentynineteen',
        'astra', 'oceanwp', 'generatepress', 'neve', 'kadence'
    ]
    
    print(f"[*] Enumerating themes...")
    for theme in common_themes:
        path = f'wp-content/themes/{theme}/'
        result = check_path(base_url, path)
        if result:
            themes_found.append(theme)
            print(f"  [+] Found: {theme}")
    
    return themes_found

def main():
    parser = argparse.ArgumentParser(description="WordPress Scanner")
    parser.add_argument("url", help="Target WordPress URL")
    parser.add_argument("--enumerate", choices=['users', 'plugins', 'themes', 'all'], 
                       default='all', help="What to enumerate")
    
    args = parser.parse_args()
    
    # Ensure URL has protocol
    base_url = args.url
    if not base_url.startswith('http'):
        base_url = 'https://' + base_url
    
    # Ensure trailing slash
    if not base_url.endswith('/'):
        base_url += '/'
    
    print("=" * 80)
    print("WordPress Scanner")
    print("=" * 80)
    print(f"[*] Target: {base_url}\n")
    
    # Detect WordPress
    print("[*] Detecting WordPress...")
    if not detect_wordpress(base_url):
        print("[-] Site does not appear to be running WordPress")
        return
    print("[+] WordPress detected!\n")
    
    # Get version
    print("[*] Detecting WordPress version...")
    version = get_wp_version(base_url)
    if version:
        print(f"[+] WordPress version: {version}\n")
    else:
        print("[-] Could not detect version\n")
    
    # Check common paths
    print("[*] Checking common paths...")
    for name, path in WP_PATHS.items():
        result = check_path(base_url, path)
        if result:
            print(f"  [+] Found: {path} ({result['size']} bytes)")
    print()
    
    # Enumeration
    if args.enumerate in ['users', 'all']:
        print("[*] Enumerating users...")
        users = enumerate_users(base_url)
        if users:
            print(f"[+] Found {len(users)} user(s):")
            for user in users:
                print(f"  - ID {user['id']}: {user['name']} (slug: {user['slug']})")
        else:
            print("[-] Could not enumerate users (REST API may be disabled)")
        print()
    
    if args.enumerate in ['plugins', 'all']:
        plugins = enumerate_plugins(base_url)
        if plugins:
            print(f"[+] Found {len(plugins)} plugin(s)")
        print()
    
    if args.enumerate in ['themes', 'all']:
        themes = enumerate_themes(base_url)
        if themes:
            print(f"[+] Found {len(themes)} theme(s)")
        print()
    
    # Summary
    print("=" * 80)
    print("RECOMMENDATIONS")
    print("=" * 80)
    print("\n[!] Security recommendations:")
    print("  - Keep WordPress core, themes, and plugins updated")
    print("  - Disable XML-RPC if not needed")
    print("  - Disable user enumeration via REST API")
    print("  - Remove readme.html and license.txt")
    print("  - Use strong passwords and 2FA")
    print("  - Install security plugins (Wordfence, Sucuri)")
    print("\n" + "=" * 80)

if __name__ == "__main__":
    main()
