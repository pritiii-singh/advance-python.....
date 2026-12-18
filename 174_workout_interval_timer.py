"""
Project 174: HIIT Workout Interval Timer
Concepts: time counting, countdown loops, terminal audio/beep notification.
"""
import time

def run_hiit(rounds=3, work_sec=5, rest_sec=3):
    print(f"\nStarting HIIT Session: {rounds} Rounds ({work_sec}s Work / {rest_sec}s Rest)\n")
    for r in range(1, rounds + 1):
        print(f"[WORK] ROUND {r} - WORK HARD! ({work_sec} seconds)")
        for s in range(work_sec, 0, -1):
            print(f"  {s}...", end=" ", flush=True)
            time.sleep(1)
        print("\n[REST] REST TIME! Relax.")
        if r < rounds:
            for s in range(rest_sec, 0, -1):
                print(f"  {s}...", end=" ", flush=True)
                time.sleep(1)
            print()
    print("\n[WINNER] WORKOUT FINISHED! GREAT JOB!")

def main():
    print("=== HIIT INTERVAL TIMER ===")
    run_hiit(rounds=3, work_sec=5, rest_sec=3)

if __name__ == "__main__":
    main()
