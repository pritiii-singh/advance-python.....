"""
Project 168: Card Deck Dealer & Poker Hand Evaluator
Concepts: itertools, tuples, collections.Counter, card evaluation logic.
"""
import random
from collections import Counter

SUITS = ["♠", "♥", "♦", "♣"]
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

def evaluate_hand(hand):
    ranks = [r for r, s in hand]
    suits = [s for r, s in hand]
    counts = Counter(ranks)
    freq = sorted(counts.values(), reverse=True)
    is_flush = len(set(suits)) == 1

    if is_flush: return "Flush!"
    if freq == [4, 1]: return "Four of a Kind!"
    if freq == [3, 2]: return "Full House!"
    if freq == [3, 1, 1]: return "Three of a Kind"
    if freq == [2, 2, 1]: return "Two Pair"
    if freq == [2, 1, 1, 1]: return "One Pair"
    return "High Card"

def main():
    print("=== 5-CARD POKER HAND EVALUATOR ===")
    deck = [(r, s) for s in SUITS for r in RANKS]
    random.shuffle(deck)
    hand = [deck.pop() for _ in range(5)]

    print(f"Dealt Hand: {' '.join(f'[{r}{s}]' for r, s in hand)}")
    print(f"Hand Evaluation: {evaluate_hand(hand)}")

if __name__ == "__main__":
    main()
