"""
Project 191: Leitner Spaced Repetition Vocab Quizzer
Concepts: flashcard box progression, spaced repetition logic.
"""
BOX_1 = [("ubiquitous", "present everywhere"), ("ephemeral", "lasting for a very short time")]
BOX_2 = [("pragmatic", "dealing with things sensibly and realistically")]
BOX_3 = [("resilient", "able to withstand or recover quickly")]

def main():
    print("=== LEITNER 3-BOX VOCAB TRAINER ===")
    print(f"Box 1 (Daily): {len(BOX_1)} words")
    print(f"Box 2 (Every 3 days): {len(BOX_2)} words")
    print(f"Box 3 (Weekly): {len(BOX_3)} words\n")

    for word, definition in list(BOX_1):
        print(f"Word: {word}")
        ans = input("Do you know this word? (y/n): ").strip().lower()
        if ans == 'y':
            print(f"Meaning: {definition} -> Promoted to Box 2! [PROMOTED]")
        else:
            print(f"Meaning: {definition} -> Kept in Box 1 for review. [REVIEW]")

if __name__ == "__main__":
    main()
