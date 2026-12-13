"""
Project 164: Magic 8-Ball Fortune Teller
Concepts: random choice, loop prompt, retro toy simulation.
"""
import random

ANSWERS = [
    # Positive
    "It is certain.", "It is decidedly so.", "Without a doubt.",
    "Yes definitely.", "You may rely on it.", "As I see it, yes.",
    # Neutral
    "Reply hazy, try again.", "Ask again later.", "Better not tell you now.",
    "Cannot predict now.", "Concentrate and ask again.",
    # Negative
    "Don't count on it.", "My reply is no.", "My sources say no.",
    "Outlook not so good.", "Very doubtful."
]

def main():
    print("=== MAGIC 8-BALL FORTUNE TELLER ===")
    while True:
        q = input("\nAsk a yes/no question (or press Enter to quit): ").strip()
        if not q: break
        print("[8-BALL] Shaking the magic ball...")
        ans = random.choice(ANSWERS)
        print(f"Answer: {ans}")

if __name__ == "__main__":
    main()
