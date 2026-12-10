"""
Project 158: Tech Acronym Expander & Generator
Concepts: dictionaries, string splitting, comprehension.
"""
ACRONYMS = {
    "API": "Application Programming Interface",
    "CLI": "Command Line Interface",
    "GUI": "Graphical User Interface",
    "CPU": "Central Processing Unit",
    "RAM": "Random Access Memory",
    "HTTP": "Hypertext Transfer Protocol",
    "JSON": "JavaScript Object Notation",
    "SQL": "Structured Query Language",
    "URL": "Uniform Resource Locator"
}

def create_acronym(phrase):
    words = phrase.split()
    return "".join(w[0].upper() for w in words if w)

def main():
    print("=== ACRONYM EXPANDER & MAKER ===")
    while True:
        print("\n1. Look up Acronym (e.g., API, JSON)")
        print("2. Create Acronym from Phrase")
        print("3. Exit")
        c = input("Choice: ").strip()
        if c == "1":
            term = input("Enter acronym: ").strip().upper()
            meaning = ACRONYMS.get(term, "Acronym not found in glossary.")
            print(f"-> {term} stands for: {meaning}")
        elif c == "2":
            phrase = input("Enter phrase: ").strip()
            print(f"-> Generated Acronym: {create_acronym(phrase)}")
        elif c == "3":
            break

if __name__ == "__main__":
    main()
