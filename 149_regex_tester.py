"""
Project 149: Interactive Regex Tester & Matcher
Concepts: regular expressions, re.finditer, capturing groups, substitutions.
"""
import re

def main():
    print("=== REGEX PATTERN MATCHING LAB ===")
    pattern = input("Enter Regex pattern (e.g. \\d{3}-\\d{4} or [a-z]+): ").strip()
    sample = input("Enter test string to evaluate: ").strip()

    try:
        regex = re.compile(pattern)
        matches = list(regex.finditer(sample))
        print(f"\nFound {len(matches)} match(es):")
        for idx, m in enumerate(matches, 1):
            print(f"Match #{idx}: '{m.group()}' at span {m.span()}")
            if m.groups():
                print(f"   Groups: {m.groups()}")
    except re.error as e:
        print(f"Invalid regex syntax: {e}")

if __name__ == "__main__":
    main()
