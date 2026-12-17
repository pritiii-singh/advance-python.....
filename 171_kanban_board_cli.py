"""
Project 171: Terminal Kanban Task Board
Concepts: dictionary columns, item transfer between stages, CLI presentation.
"""
BOARD = {
    "Todo": ["Set up repo", "Write documentation"],
    "In Progress": ["Build feature 101-200"],
    "Done": ["Draft project specs"]
}

def display_board():
    print("\n" + "=" * 50)
    for col, tasks in BOARD.items():
        print(f"[LIST] {col.upper()} ({len(tasks)}):")
        for idx, t in enumerate(tasks, 1):
            print(f"   {idx}. {t}")
    print("=" * 50)

def main():
    print("=== CLI KANBAN BOARD ===")
    while True:
        display_board()
        print("\n1. Add Task to Todo | 2. Move Task to Next Column | 3. Exit")
        c = input("Option: ").strip()
        if c == "1":
            t = input("Task title: ").strip()
            if t: BOARD["Todo"].append(t)
        elif c == "2":
            col = input("Move from (Todo / In Progress): ").strip()
            if col in ["Todo", "In Progress"] and BOARD[col]:
                task = BOARD[col].pop(0)
                next_col = "In Progress" if col == "Todo" else "Done"
                BOARD[next_col].append(task)
                print(f"Moved '{task}' -> {next_col}")
        elif c == "3":
            break

if __name__ == "__main__":
    main()
