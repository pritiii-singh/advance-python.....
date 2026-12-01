"""
Project 140: Simon Memory Sequence Game
Concepts: random sequences, time delay, terminal clear simulation, memory challenge.
"""
import random
import time

def main():
    print("=== SIMON SAYS MEMORY CHALLENGE ===")
    print("Memorize the sequence of digits that flash on screen!")
    input("Press ENTER to begin...")

    sequence = []
    level = 1

    while True:
        sequence.append(str(random.randint(1, 9)))
        print(f"\n--- LEVEL {level} ---")
        time.sleep(0.5)
        print("Sequence: " + " ".join(sequence))
        time.sleep(1.0 + (level * 0.4))
        # Clear screen by printing newlines
        print("\n" * 40)

        guess = input("Enter the sequence (without spaces): ").strip()
        if guess == "".join(sequence):
            print("[SUCCESS] Correct! Next level!")
            level += 1
        else:
            print(f"[X] Wrong! The sequence was: {''.join(sequence)}")
            print(f"Final Score: Reached Level {level}!")
            break

if __name__ == "__main__":
    main()
