import requests
import socket
import ssl

def check_https(url):
    return url.startswith("https://")

def get_ip(domain):
    try:
        return socket.gethostbyname(domain)
    except:
        return "Unable to resolve IP"

def scan_website():
    url = input("Enter website URL (example: https://example.com): ").strip()
    domain = url.replace("https://", "").replace("http://", "").split("/")[0]

    print("\n--- Security Scan Report ---")

    print("HTTPS Enabled:", "YES" if check_https(url) else "NO")
    print("IP Address:", get_ip(domain))

    try:
        response = requests.get(url, timeout=5)
        headers = response.headers

        print("\nSecurity Headers:")
        print("Content-Security-Policy:", headers.get("Content-Security-Policy", "Not Found"))
        print("X-Frame-Options:", headers.get("X-Frame-Options", "Not Found"))
        print("X-Content-Type-Options:", headers.get("X-Content-Type-Options", "Not Found"))

    except:
        print("Unable to connect to website")

scan_website()
