"""
Project 194: Email Validator & Domain Extractor
Concepts: regular expressions, domain extraction, user/domain split.
"""
import re

EMAIL_REGEX = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"

def validate_email(email):
    if re.match(EMAIL_REGEX, email):
        user, domain = email.split("@")
        return True, user, domain
    return False, None, None

def main():
    print("=== EMAIL SYNTAX VALIDATOR ===")
    test_emails = ["alice@example.com", "developer.coder@company.org", "invalid-email@", "user@domain"]
    for e in test_emails:
        valid, u, d = validate_email(e)
        if valid:
            print(f"[OK] {e:<30} -> Valid! (User: {u}, Domain: {d})")
        else:
            print(f"[X] {e:<30} -> Invalid email format")

if __name__ == "__main__":
    main()
