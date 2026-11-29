"""
Project 135: Calendar Day & Monthly Calendar Viewer
Concepts: calendar module, datetime calculations, weekday formatting.
"""
import calendar
import datetime

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

def main():
    print("=== CALENDAR & DAY FINDER ===")
    while True:
        print("\n1. Find day of the week for specific date")
        print("2. Display full month calendar")
        print("3. Exit")
        c = input("Choice (1-3): ").strip()

        if c == "1":
            date_str = input("Enter date (YYYY-MM-DD): ").strip()
            try:
                dt = datetime.datetime.strptime(date_str, "%Y-%m-%d")
                weekday = DAYS[dt.weekday()]
                print(f"-> {date_str} falls on a {weekday}!")
            except ValueError:
                print("Invalid date format. Please use YYYY-MM-DD.")
        elif c == "2":
            year = int(input("Year (e.g. 2026): "))
            month = int(input("Month (1-12): "))
            print("\n" + calendar.month(year, month))
        elif c == "3":
            break

if __name__ == "__main__":
    main()
