"""
Project 151: Speed Reading RSVP Streamer
Concepts: time delay, terminal in-place line overwriting, WPM calculation.
"""
import time
import sys

SAMPLE_TEXT = """Speed reading is any of many methods used to increase the rate of reading without severely reducing comprehension or memory. Rapid Serial Visual Presentation allows readers to consume text one word at a time without moving their eyes across a page."""

def stream_rsvp(text, wpm=300):
    words = text.split()
    delay = 60.0 / wpm
    print(f"\nStreaming at {wpm} WPM (Words Per Minute)...\n")
    time.sleep(1)

    for word in words:
        sys.stdout.write(f"\r    [  {word.center(20)}  ]    ")
        sys.stdout.flush()
        time.sleep(delay)
    print("\n\nFinished reading session!")

def main():
    print("=== RAPID SPEED READING (RSVP) ===")
    speed = int(input("Enter reading speed in WPM (e.g. 250, 350, 500) [300]: ") or 300)
    user_txt = input("Enter custom text (or press Enter for sample): ").strip()
    stream_rsvp(user_txt if user_txt else SAMPLE_TEXT, speed)

if __name__ == "__main__":
    main()
