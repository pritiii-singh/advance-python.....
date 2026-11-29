"""
Project 136: Terminal Digital Clock (Large ASCII Digits)
Concepts: 2D string slicing, time formatting, dictionary character rendering.
"""
import datetime

DIGITS = {
    '0': [" _ ", "| |", "|_|"],
    '1': ["   ", "  |", "  |"],
    '2': [" _ ", " _|", "|_ "],
    '3': [" _ ", " _|", " _|"],
    '4': ["   ", "|_|", "  |"],
    '5': [" _ ", "|_ ", " _|"],
    '6': [" _ ", "|_ ", "|_|"],
    '7': [" _ ", "  |", "  |"],
    '8': [" _ ", "|_|", "|_|"],
    '9': [" _ ", "|_|", " _|"],
    ':': ["   ", " . ", " . "]
}

def render_ascii_time(time_str):
    lines = ["", "", ""]
    for ch in time_str:
        art = DIGITS.get(ch, ["   ", "   ", "   "])
        for r in range(3):
            lines[r] += art[r] + " "
    return "\n".join(lines)

def main():
    now = datetime.datetime.now()
    time_str = now.strftime("%H:%M:%S")
    date_str = now.strftime("%A, %B %d, %Y")

    print("=== TERMINAL DIGITAL CLOCK ===")
    print(f"Date: {date_str}\n")
    print(render_ascii_time(time_str))
    print(f"\nCurrent exact time: {time_str}")

if __name__ == "__main__":
    main()
