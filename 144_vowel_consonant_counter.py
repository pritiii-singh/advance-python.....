"""
Project 144: Character & Phonetic Breakdown Analyzer
Concepts: string membership testing, character classifications, percentage bars.
"""
def analyze_characters(text):
    vowels = "aeiou"
    counts = {"vowels": 0, "consonants": 0, "digits": 0, "spaces": 0, "special": 0}

    for ch in text:
        if ch.isalpha():
            if ch.lower() in vowels:
                counts["vowels"] += 1
            else:
                counts["consonants"] += 1
        elif ch.isdigit():
            counts["digits"] += 1
        elif ch.isspace():
            counts["spaces"] += 1
        else:
            counts["special"] += 1

    return counts

def main():
    print("=== VOWEL, CONSONANT & CHARACTER INSPECTOR ===")
    sample = input("Enter text string: ")
    res = analyze_characters(sample)

    total = len(sample)
    print(f"\nTotal Characters: {total}")
    for k, v in res.items():
        pct = (v / total * 100) if total > 0 else 0
        print(f" • {k.capitalize():<12}: {v:>3} ({pct:>5.1f}%)")

if __name__ == "__main__":
    main()
