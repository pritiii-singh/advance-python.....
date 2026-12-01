"""
Project 139: Inspiring Quote & Motivation Generator
Concepts: lists of dictionaries, filtering by tag, random selection.
"""
import random

QUOTES = [
    {"author": "Alan Turing", "quote": "Sometimes it is the people no one imagines anything of who do the things that no one can imagine.", "tag": "Tech"},
    {"author": "Grace Hopper", "quote": "The most dangerous phrase in the language is: We've always done it this way.", "tag": "Tech"},
    {"author": "Steve Jobs", "quote": "The only way to do great work is to love what you do.", "tag": "Motivation"},
    {"author": "Marcus Aurelius", "quote": "You have power over your mind - not outside events. Realize this, and you will find strength.", "tag": "Wisdom"},
    {"author": "Albert Einstein", "quote": "In the middle of difficulty lies opportunity.", "tag": "Motivation"}
]

def main():
    print("=== INSPIRING QUOTE GENERATOR ===")
    tags = list(set(q["tag"] for q in QUOTES))
    print(f"Categories: {', '.join(tags)}")
    cat = input("Choose category or press Enter for random: ").strip().capitalize()

    pool = [q for q in QUOTES if q["tag"] == cat] if cat in tags else QUOTES
    chosen = random.choice(pool)

    print("\n" + "=" * 55)
    print(f'"{chosen["quote"]}"')
    print(f"                                   — {chosen['author']} ({chosen['tag']})")
    print("=" * 55)

if __name__ == "__main__":
    main()
