"""
Project 197: Procedural ASCII Art Landscape Generator
Concepts: nested loops, procedural gradients, string building.
"""
import math

def generate_landscape():
    width, height = 50, 10
    lines = []
    for y in range(height):
        row = []
        for x in range(width):
            wave = int(math.sin(x / 5.0) * 3 + 4)
            if y < 2 and x == 40:
                row.append("*") # Sun
            elif y == wave:
                row.append("~") # Horizon
            elif y > wave:
                row.append("#") # Ground
            else:
                row.append(" ") # Sky
        lines.append("".join(row))
    return "\n".join(lines)

def main():
    print("=== PROCEDURAL ASCII LANDSCAPE ART ===")
    print(generate_landscape())

if __name__ == "__main__":
    main()
