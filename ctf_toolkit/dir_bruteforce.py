#!/usr/bin/env python3
"""
Directory Bruteforcer - Find hidden directories and files (like dirb/gobuster)
"""
import requests
import argparse
import concurrent.futures
from urllib.parse import urljoin

# Disable SSL warnings
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Common directory/file wordlist
COMMON_PATHS = [
    "admin", "administrator", "login", "cms", "wp-admin", "wp-login.php",
    "backup", "backups", "bak", "old", "new", "test", "dev", "development",
    "staging", "prod", "production", "api", "v1", "v2", "rest",
    "config", "configuration", "configs", "settings", "setup", "install",
    "upload", "uploads", "files", "images", "img", "media", "assets",
    "static", "public", "private", "secret", "hidden", "temp", "tmp",
    ".git", ".svn", ".env", ".htaccess", ".htpasswd", "web.config",
    "robots.txt", "sitemap.xml", "crossdomain.xml", "phpinfo.php",
    "info.php", "test.php", "shell.php", "admin.php", "index.php~",
    "database", "db", "sql", "mysql", "dump", "backup.sql", "db.sql",
    "user", "users", "account", "accounts", "profile", "profiles",
    "dashboard", "panel", "cpanel", "plesk", "webmail", "mail",
    "phpmyadmin", "pma", "adminer", "mysql-admin", "manager",
    "console", "terminal", "shell", "cmd", "execute", "exec",
    "download", "downloads", "archive", "archives", "zip", "tar.gz",
    "log", "logs", "access.log", "error.log", "debug", "trace",
    "includes", "inc", "lib", "libraries", "vendor", "node_modules",
    "source", "src", "app", "application", "core", "system",
    "cgi-bin", "bin", "scripts", "js", "css", "fonts", "doc", "docs"
]

# Common file extensions
FILE_EXTENSIONS = [
    "", ".php", ".html", ".asp", ".aspx", ".jsp", ".do", ".action",
    ".txt", ".bak", ".old", ".zip", ".tar.gz", ".sql", ".log"
]

def check_path(base_url, path, show_size=True):
    """Check if a path exists"""
    url = urljoin(base_url, path)
    
    try:
        response = requests.get(
            url,
            timeout=10,
            verify=False,
            allow_redirects=False
        )
        
        # Consider 200-299 and 403 as "found"
        if response.status_code in range(200, 300) or response.status_code == 403:
            size = len(response.content)
            status = response.status_code
            return {
                'path': path,
                'url': url,
                'status': status,
                'size': size
            }
        
        return None
        
    except Exception:
        return None

def bruteforce(base_url, wordlist, threads=10, extensions=None):
    """Bruteforce directories and files"""
    
    # Build full wordlist with extensions
    full_wordlist = []
    if extensions:
        for word in wordlist:
            for ext in extensions:
                full_wordlist.append(word + ext)
    else:
        full_wordlist = wordlist
    
    print(f"[*] Testing {len(full_wordlist)} paths with {threads} threads...\n")
    
    found = []
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as executor:
        futures = {executor.submit(check_path, base_url, path): path 
                  for path in full_wordlist}
        
        completed = 0
        total = len(full_wordlist)
        
        for future in concurrent.futures.as_completed(futures):
            completed += 1
            if completed % 20 == 0:
                print(f"[>] Progress: {completed}/{total} ({len(found)} found)", end='\r')
            
            result = future.result()
            if result:
                found.append(result)
                status_color = '\033[92m' if result['status'] == 200 else '\033[93m'
                reset = '\033[0m'
                print(f"\n{status_color}[{result['status']}]{reset} {result['url']:<60} ({result['size']} bytes)")
    
    return found

def main():
    parser = argparse.ArgumentParser(description="Directory/File Bruteforcer")
    parser.add_argument("url", help="Target URL (e.g., http://example.com)")
    parser.add_argument("--wordlist", help="Custom wordlist file (one path per line)")
    parser.add_argument("--threads", type=int, default=10, help="Number of threads (default: 10)")
    parser.add_argument("--extensions", help="Comma-separated extensions (e.g., .php,.html)")
    parser.add_argument("--no-extensions", action="store_true", help="Don't add extensions")
    
    args = parser.parse_args()
    
    # Ensure URL has protocol
    if not args.url.startswith('http'):
        args.url = 'http://' + args.url
    
    # Load wordlist
    if args.wordlist:
        try:
            with open(args.wordlist, 'r') as f:
                wordlist = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print(f"[!] Wordlist not found: {args.wordlist}")
            return
    else:
        wordlist = COMMON_PATHS
    
    # Handle extensions
    if args.no_extensions:
        extensions = None
    elif args.extensions:
        extensions = [''] + ['.' + ext.strip().lstrip('.') for ext in args.extensions.split(',')]
    else:
        extensions = FILE_EXTENSIONS
    
    print("=" * 80)
    print("Directory/File Bruteforcer")
    print("=" * 80)
    print(f"Target: {args.url}")
    print(f"Wordlist: {len(wordlist)} base words")
    if extensions:
        print(f"Extensions: {', '.join(extensions)}")
    print()
    
    # Run bruteforce
    results = bruteforce(args.url, wordlist, args.threads, extensions)
    
    # Summary
    print("\n\n" + "=" * 80)
    print(f"[+] Found {len(results)} accessible paths")
    print("=" * 80)
    
    if results:
        # Group by status code
        by_status = {}
        for r in results:
            status = r['status']
            if status not in by_status:
                by_status[status] = []
            by_status[status].append(r)
        
        for status in sorted(by_status.keys()):
            print(f"\n[{status}] - {len(by_status[status])} paths:")
            for r in by_status[status][:10]:  # Show first 10
                print(f"  {r['url']}")
            if len(by_status[status]) > 10:
                print(f"  ... and {len(by_status[status]) - 10} more")
        
        # Save results
        output_file = "dirbrute_results.txt"
        with open(output_file, 'w') as f:
            for r in results:
                f.write(f"[{r['status']}] {r['url']} ({r['size']} bytes)\n")
        print(f"\n[*] Results saved to: {output_file}")

if __name__ == "__main__":
    main()
