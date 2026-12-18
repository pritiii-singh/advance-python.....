"""
Project 173: Vigenère Cipher Encryption & Decryption
Concepts: polyalphabetic substitution, key repeating, character offset math.
"""
def vigenere(text, key, mode="encrypt"):
    result = []
    key = key.upper()
    key_idx = 0

    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            shift = ord(key[key_idx % len(key)]) - ord('A')
            if mode == "decrypt": shift = -shift
            shifted = (ord(ch) - base + shift) % 26 + base
            result.append(chr(shifted))
            key_idx += 1
        else:
            result.append(ch)
    return "".join(result)

def main():
    print("=== VIGENÈRE CIPHER ===")
    text = input("Enter text: ")
    key = input("Enter secret key word: ") or "KEY"

    encrypted = vigenere(text, key, "encrypt")
    decrypted = vigenere(encrypted, key, "decrypt")

    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")

if __name__ == "__main__":
    main()
