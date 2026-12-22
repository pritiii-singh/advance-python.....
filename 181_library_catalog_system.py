"""
Project 181: Library Catalog & Borrowing System
Concepts: classes, object state, borrowing logic, overdue tracking.
"""
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

class Library:
    def __init__(self):
        self.books = [
            Book("Clean Code", "Robert C. Martin"),
            Book("The Pragmatic Programmer", "Andy Hunt"),
            Book("Design Patterns", "Gang of Four")
        ]

    def list_books(self):
        print("\n=== LIBRARY CATALOG ===")
        for i, b in enumerate(self.books, 1):
            status = "Borrowed [BORROWED]" if b.is_borrowed else "Available [AVAILABLE]"
            print(f"{i}. {b.title} by {b.author} [{status}]")

    def borrow_book(self, index):
        if 0 <= index < len(self.books):
            b = self.books[index]
            if not b.is_borrowed:
                b.is_borrowed = True
                print(f"Successfully checked out: {b.title}")
            else:
                print("Sorry, book is already checked out.")

def main():
    lib = Library()
    lib.list_books()
    lib.borrow_book(0)
    lib.list_books()

if __name__ == "__main__":
    main()
