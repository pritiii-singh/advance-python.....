"""
Project 175: Coin Toss & Law of Large Numbers
Concepts: Monte Carlo simulation, convergence toward 50%, probability tracking.
"""
import random

def simulate(flips):
    heads = 0
    for i in range(1, flips + 1):
        if random.random() < 0.5:
            heads += 1
    pct = (heads / flips) * 100
    print(f"Flips: {flips:>7} | Heads: {heads:>6} | Heads %: {pct:6.2f}% (Diff from 50%: {abs(pct - 50):5.2f}%)")

def main():
    print("=== LAW OF LARGE NUMBERS (COIN FLIP SIMULATOR) ===")
    for count in [10, 100, 1000, 10000, 100000]:
        simulate(count)

if __name__ == "__main__":
    main()
