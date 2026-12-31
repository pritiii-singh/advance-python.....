"""
Project 200: Milestone Project - Interactive Terminal Portfolio
Concepts: full CLI application design, menu dispatch, modular functions.
"""
DEV_PROFILE = {
    "name": "Alex Developer",
    "title": "Software Engineer & Python Specialist",
    "skills": ["Python", "Algorithms", "APIs", "Data Structures", "Automation"],
    "bio": "Passionate software builder crafting clean, elegant, and efficient code.",
    "projects": [
        "Projects 101-125: Fundamentals & Core Logic",
        "Projects 126-150: Practical Utilities & Classic Games",
        "Projects 151-175: Data Formats, Math & Crypto",
        "Projects 176-200: Advanced Architecture & OOP Simulations"
    ]
}

def main():
    print("=" * 55)
    print(f"   WELCOME TO {DEV_PROFILE['name'].upper()}'S TERMINAL PORTFOLIO   ")
    print(f"   {DEV_PROFILE['title']}   ")
    print("=" * 55)

    while True:
        print("\nNavigation Menu:")
        print("1. About Me & Bio")
        print("2. Technical Skills")
        print("3. Showcase Projects (101 - 200)")
        print("4. Contact Information")
        print("5. Exit Portfolio")

        choice = input("\nSelect section (1-5): ").strip()
        if choice == "1":
            print(f"\n[BIO] BIO:\n{DEV_PROFILE['bio']}")
        elif choice == "2":
            print(f"\n[SKILLS] SKILLS:\n" + " • ".join(DEV_PROFILE["skills"]))
        elif choice == "3":
            print("\n[PROMOTED] HIGHLIGHTED PYTHON PROJECTS:")
            for p in DEV_PROFILE["projects"]:
                print(f"  • {p}")
        elif choice == "4":
            print("\n[CONTACT] CONTACT:\nEmail: developer@example.org | GitHub: github.com/python-dev")
        elif choice == "5":
            print("\nThank you for exploring the portfolio! Have a wonderful day! [STAR]")
            break

if __name__ == "__main__":
    main()
