"""
Project 178: Music Playlist Manager
Concepts: lists of dictionaries, duration math (minutes/seconds), shuffle.
"""
import random

PLAYLIST = [
    {"title": "Bohemian Rhapsody", "artist": "Queen", "duration": 354},
    {"title": "Hotel California", "artist": "Eagles", "duration": 390},
    {"title": "Imagine", "artist": "John Lennon", "duration": 183},
    {"title": "Billie Jean", "artist": "Michael Jackson", "duration": 294}
]

def format_duration(sec):
    m, s = divmod(sec, 60)
    return f"{m}:{s:02d}"

def main():
    print("=== MUSIC PLAYLIST MANAGER ===")
    total_time = sum(track["duration"] for track in PLAYLIST)
    print(f"Total Tracks: {len(PLAYLIST)} | Total Duration: {format_duration(total_time)}\n")

    for i, t in enumerate(PLAYLIST, 1):
        print(f"{i}. {t['title']} - {t['artist']} [{format_duration(t['duration'])}]")

    print("\nShuffled Track Order:")
    shuffled = list(PLAYLIST)
    random.shuffle(shuffled)
    for i, t in enumerate(shuffled, 1):
        print(f"  Track #{i}: {t['title']}")

if __name__ == "__main__":
    main()
