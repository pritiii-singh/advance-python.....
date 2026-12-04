"""
Project 145: Mock User Persona & Profile Generator
Concepts: pseudo-random synthesis, string templating, mock datasets.
"""
import random

FIRST_NAMES = ["Alex", "Jordan", "Taylor", "Morgan", "Sam", "Casey", "Riley", "Avery"]
LAST_NAMES = ["Smith", "Chen", "Patel", "Garcia", "Kim", "Muller", "Tanaka", "Silva"]
CITIES = ["New York", "London", "Tokyo", "Berlin", "Toronto", "Sydney", "Singapore"]
ROLES = ["Data Scientist", "Frontend Dev", "DevOps Engineer", "Product Manager", "UX Designer"]
DOMAINS = ["example.com", "techmail.org", "codemail.io", "webcorp.net"]

def generate_persona():
    fname = random.choice(FIRST_NAMES)
    lname = random.choice(LAST_NAMES)
    city = random.choice(CITIES)
    role = random.choice(ROLES)
    age = random.randint(22, 58)
    email = f"{fname.lower()}.{lname.lower()}{random.randint(10,99)}@{random.choice(DOMAINS)}"
    phone = f"+1-{random.randint(200,999)}-{random.randint(100,999)}-{random.randint(1000,9999)}"

    return {
        "Name": f"{fname} {lname}",
        "Role": role,
        "Age": age,
        "City": city,
        "Email": email,
        "Phone": phone
    }

def main():
    print("=== MOCK USER PERSONA GENERATOR ===")
    count = int(input("How many personas to generate? (e.g. 3): ") or 3)
    for i in range(1, count + 1):
        p = generate_persona()
        print(f"\n--- Persona #{i} ---")
        for k, v in p.items():
            print(f"{k:<8}: {v}")

if __name__ == "__main__":
    main()
