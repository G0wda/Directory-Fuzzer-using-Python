import requests
from concurrent.futures import ThreadPoolExecutor

TARGET = "https://example.com"
WORDLIST = "common.txt"
EXTENSIONS = ["", ".php", ".html", ".bak"]

STATUS_CODES = [200,401,403]

def check(word):
        url = f"{TARGET}/{word}"
        try:
            r = requests.get(url, timeout=5)
            if requests.status_codes in  STATUS_CODES :
                 print(f"[+] {url} ({r.status_code})")
        except:
            pass

def main():
    with open(WORDLIST) as f:
        words = [line.strip() for line in f]

    with ThreadPoolExecutor(max_workers=50) as executor:
        executor.map(check, words)

if __name__ == "__main__":
    main()
