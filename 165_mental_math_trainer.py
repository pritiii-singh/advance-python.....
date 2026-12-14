"""
Project 165: Mental Math Speed Trainer
Concepts: random operations, time measurement, math drill scoring.
"""
import random
import time

def main():
    print("=== MENTAL MATH SPEED TRAINER ===")
    rounds = 5
    score = 0
    start_time = time.time()

    for i in range(1, rounds + 1):
        op = random.choice(["+", "-", "*"])
        if op == "*":
            a, b = random.randint(2, 12), random.randint(2, 12)
        else:
            a, b = random.randint(10, 99), random.randint(10, 99)
        ans = a + b if op == "+" else (a - b if op == "-" else a * b)

        user_ans = input(f"Q{i}: {a} {op} {b} = ")
        if user_ans.strip() == str(ans):
            print("[OK] Correct!")
            score += 1
        else:
            print(f"[X] Incorrect! Answer was {ans}")

    elapsed = time.time() - start_time
    print(f"\nTest Complete! Score: {score}/{rounds} in {elapsed:.1f} seconds.")

if __name__ == "__main__":
    main()
