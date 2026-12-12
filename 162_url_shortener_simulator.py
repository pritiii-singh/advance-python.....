"""
Project 162: URL Shortener Simulator
Concepts: hash tokens, dictionaries, redirection lookup simulation.
"""
import random
import string

URL_DB = {}

def shorten_url(long_url):
    chars = string.ascii_letters + string.digits
    while True:
        code = "".join(random.choices(chars, k=6))
        if code not in URL_DB:
            URL_DB[code] = {"url": long_url, "clicks": 0}
            return f"https://tiny.mock/{code}"

def main():
    print("=== URL SHORTENER SIMULATOR ===")
    while True:
        print("\n1. Shorten URL | 2. Access Short URL | 3. Exit")
        c = input("Choice: ").strip()
        if c == "1":
            target = input("Enter long URL: ").strip()
            short = shorten_url(target)
            print(f"[LINK] Shortened Link: {short}")
        elif c == "2":
            code = input("Enter 6-char code (e.g. from https://tiny.mock/XXXXXX): ").strip().split("/")[-1]
            if code in URL_DB:
                URL_DB[code]["clicks"] += 1
                print(f"Redirecting to: {URL_DB[code]['url']} (Total Clicks: {URL_DB[code]['clicks']})")
            else:
                print("Short code not found.")
        elif c == "3":
            break

if __name__ == "__main__":
    main()
