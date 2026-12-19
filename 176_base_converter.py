"""
Project 176: Number Base Converter
Concepts: base representation, string parsing, conversion between bases 2 to 36.
"""
def convert_base(num_str, from_base, to_base):
    val = int(num_str, from_base)
    if val == 0: return "0"
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    res = []
    while val > 0:
        res.append(digits[val % to_base])
        val //= to_base
    return "".join(reversed(res))

def main():
    print("=== NUMBER BASE CONVERTER ===")
    val_str = input("Enter number string (e.g. 255 or 1010): ").strip()
    from_b = int(input("Current base (2, 8, 10, 16): "))
    to_b = int(input("Target base (2, 8, 10, 16): "))
    res = convert_base(val_str, from_b, to_b)
    print(f"-> ({val_str}) base {from_b} = ({res}) base {to_b}")

if __name__ == "__main__":
    main()
