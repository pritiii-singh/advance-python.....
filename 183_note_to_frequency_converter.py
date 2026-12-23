"""
Project 183: Musical Pitch to Frequency Converter
Concepts: exponential frequency math (A4 = 440Hz), semitone distance.
"""
NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]

def note_to_freq(note_name, octave):
    # A4 is standard pitch at 440 Hz (octave 4, index 9 in NOTES)
    note_idx = NOTES.index(note_name.upper())
    semitones_from_c0 = (octave * 12) + note_idx
    semitones_from_a4 = semitones_from_c0 - ((4 * 12) + 9)
    freq = 440.0 * (2.0 ** (semitones_from_a4 / 12.0))
    return freq

def main():
    print("=== MUSICAL NOTE TO FREQUENCY CONVERTER ===")
    for note, octv in [("A", 4), ("C", 4), ("E", 4), ("C", 5)]:
        hz = note_to_freq(note, octv)
        print(f"Pitch {note}{octv} = {hz:.2f} Hz")

if __name__ == "__main__":
    main()
