"""
Project 182: Lexicon Sentiment Analyzer
Concepts: sets, tokenization, polarity scoring (-1.0 to +1.0).
"""
POSITIVE = {"good", "great", "excellent", "amazing", "love", "wonderful", "fantastic", "awesome", "happy"}
NEGATIVE = {"bad", "terrible", "awful", "hate", "worst", "horrible", "sad", "disappointed", "poor"}

def analyze_sentiment(text):
    words = [w.strip(".,!?:;").lower() for w in text.split()]
    pos_count = sum(1 for w in words if w in POSITIVE)
    neg_count = sum(1 for w in words if w in NEGATIVE)
    score = pos_count - neg_count
    total = pos_count + neg_count

    if total == 0: polarity = "Neutral"
    elif score > 0: polarity = "Positive :-)"
    elif score < 0: polarity = "Negative :-("
    else: polarity = "Mixed / Neutral"

    return polarity, pos_count, neg_count

def main():
    print("=== SENTIMENT ANALYSIS TOOL ===")
    sample = input("Enter sentence to evaluate: ").strip() or "This project has amazing features and excellent documentation!"
    polarity, pos, neg = analyze_sentiment(sample)
    print(f"\nText: \"{sample}\"")
    print(f"Polarity: {polarity} (Positive words: {pos}, Negative words: {neg})")

if __name__ == "__main__":
    main()
