"""
Project 186: Audio Frequency Tone & Bell Player
Concepts: platform detection, system alerts, audio frequency timing.
"""
import sys
import time

def beep():
    # Standard terminal bell character
    sys.stdout.write('\a')
    sys.stdout.flush()

def main():
    print("=== TERMINAL AUDIO TONE PLAYER ===")
    print("Playing 3 rhythmic tone alerts...")
    for i in range(1, 4):
        print(f"Beep #{i}")
        beep()
        time.sleep(0.5)
    print("Done!")

if __name__ == "__main__":
    main()
