"""
Project 142: Terminal Typing Speed & Accuracy Tester
Concepts: time tracking, string diffing, WPM & accuracy metrics.
"""
import time

PROMPTS = [
    "The quick brown fox jumps over the lazy dog.",
    "Python is an interpreted high-level general-purpose programming language.",
    "Consistency and daily practice turn beginners into great software engineers."
]

def evaluate_typing(prompt, user_input, elapsed_seconds):
    prompt_words = prompt.split()
    user_words = user_input.split()

    correct_words = sum(1 for p, u in zip(prompt_words, user_words) if p == u)
    total_words = len(user_words)
    accuracy = (correct_words / len(prompt_words)) * 100 if prompt_words else 0

    minutes = elapsed_seconds / 60.0
    wpm = (total_words / minutes) if minutes > 0 else 0

    return wpm, accuracy

def main():
    import random
    prompt = random.choice(PROMPTS)
    print("=== TYPING SPEED TEST ===")
    print("Type the text below as quickly and accurately as possible:\n")
    print(f"\"{prompt}\"\n")

    input("Press ENTER when ready to start typing...")
    start_time = time.time()
    user_text = input("\n> ")
    elapsed = time.time() - start_time

    wpm, acc = evaluate_typing(prompt, user_text, elapsed)
    print(f"\nTime Taken: {elapsed:.2f} seconds")
    print(f"Speed: {wpm:.1f} Words Per Minute (WPM)")
    print(f"Accuracy: {acc:.1f}%")

if __name__ == "__main__":
    main()
