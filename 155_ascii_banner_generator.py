"""
Project 155: Simple ASCII Art Banner Generator
Concepts: dictionary letter mapping, string concatenation across lines.
"""
LETTER_MAP = {
    'A': [" ### ", "#   #", "#####", "#   #", "#   #"],
    'B': ["#### ", "#   #", "#### ", "#   #", "#### "],
    'C': [" ####", "#    ", "#    ", "#    ", " ####"],
    'D': ["#### ", "#   #", "#   #", "#   #", "#### "],
    'E': ["#####", "#    ", "#### ", "#    ", "#####"],
    'P': ["#### ", "#   #", "#### ", "#    ", "#    "],
    'Y': ["#   #", " # # ", "  #  ", "  #  ", "  #  "],
    'T': ["#####", "  #  ", "  #  ", "  #  ", "  #  "],
    'H': ["#   #", "#   #", "#####", "#   #", "#   #"],
    'O': [" ### ", "#   #", "#   #", "#   #", " ### "],
    'N': ["#   #", "##  #", "# # #", "#  ##", "#   #"],
    ' ': ["     ", "     ", "     ", "     ", "     "]
}

def render_banner(word):
    word = word.upper()
    lines = ["", "", "", "", ""]
    for ch in word:
        art = LETTER_MAP.get(ch, ["#####", "#   #", "#####", "#   #", "#####"])
        for row in range(5):
            lines[row] += art[row] + "  "
    return "\n".join(lines)

def main():
    print("=== ASCII BANNER GENERATOR ===")
    text = input("Enter word (letters A, B, C, D, E, P, Y, T, H, O, N): ").strip() or "PYTHON"
    print("\n" + render_banner(text))

if __name__ == "__main__":
    main()
