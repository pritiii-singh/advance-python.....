"""
Project 157: Luhn Algorithm Card Number Validator
Concepts: string indexing, reverse iteration, arithmetic checksums.
"""
def validate_luhn(card_number):
    clean = card_number.replace(" ", "").replace("-", "")
    if not clean.isdigit() or len(clean) < 13:
        return False, "Invalid length or characters"

    digits = [int(d) for d in clean]
    checksum = 0
    reverse_digits = digits[::-1]

    for idx, d in enumerate(reverse_digits):
        if idx % 2 == 1:
            doubled = d * 2
            checksum += (doubled - 9) if doubled > 9 else doubled
        else:
            checksum += d

    is_valid = (checksum % 10 == 0)
    
    # Identify network
    brand = "Unknown"
    if clean.startswith("4"): brand = "Visa"
    elif clean.startswith(("51", "52", "53", "54", "55")): brand = "Mastercard"
    elif clean.startswith(("34", "37")): brand = "American Express"

    return is_valid, brand

def main():
    print("=== LUHN ALGORITHM CARD VALIDATOR ===")
    card = input("Enter card number to check: ").strip()
    valid, brand = validate_luhn(card)

    if valid:
        print(f"[OK] Card number is VALID (Issuer: {brand})")
    else:
        print(f"[X] Card number is INVALID")

if __name__ == "__main__":
    main()
