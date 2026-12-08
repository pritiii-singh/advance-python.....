"""
Project 154: SQLite Notes Manager
Concepts: sqlite3 module, database tables, SQL queries (SELECT, INSERT, DELETE).
"""
import sqlite3
import datetime

DB_NAME = "notes_app.db"

def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

def add_note(title, content):
    with sqlite3.connect(DB_NAME) as conn:
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        conn.execute("INSERT INTO notes (title, content, created_at) VALUES (?, ?, ?)", (title, content, now))

def list_notes():
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute("SELECT id, title, created_at FROM notes ORDER BY id DESC")
        return cur.fetchall()

def main():
    init_db()
    print("=== SQLITE NOTES MANAGER ===")
    while True:
        print("\n1. List Notes | 2. Add Note | 3. Exit")
        c = input("Option: ").strip()
        if c == "1":
            notes = list_notes()
            if not notes:
                print("No notes found.")
            for n_id, title, dt in notes:
                print(f"[{n_id}] {title:<25} ({dt})")
        elif c == "2":
            t = input("Note title: ").strip()
            b = input("Note body: ").strip()
            add_note(t, b)
            print("Note saved to database!")
        elif c == "3":
            break

if __name__ == "__main__":
    main()
