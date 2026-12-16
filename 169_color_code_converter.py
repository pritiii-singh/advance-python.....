"""
Project 169: Hex to RGB and RGB to HSL Converter
Concepts: bit parsing, math normalization, color space formulas.
"""
def hex_to_rgb(hex_code):
    clean = hex_code.lstrip("#")
    return tuple(int(clean[i:i+2], 16) for i in (0, 2, 4))

def rgb_to_hsl(r, g, b):
    r_norm, g_norm, b_norm = r / 255.0, g / 255.0, b / 255.0
    c_max = max(r_norm, g_norm, b_norm)
    c_min = min(r_norm, g_norm, b_norm)
    delta = c_max - c_min

    l = (c_max + c_min) / 2.0
    if delta == 0:
        h = s = 0
    else:
        s = delta / (1 - abs(2 * l - 1))
        if c_max == r_norm:
            h = ((g_norm - b_norm) / delta) % 6
        elif c_max == g_norm:
            h = ((b_norm - r_norm) / delta) + 2
        else:
            h = ((r_norm - g_norm) / delta) + 4
        h = round(h * 60)

    return h, round(s * 100), round(l * 100)

def main():
    print("=== COLOR CODE CONVERTER ===")
    code = input("Enter Hex color (e.g. #3498DB): ").strip() or "#3498DB"
    rgb = hex_to_rgb(code)
    h, s, l = rgb_to_hsl(*rgb)

    print(f"\nHEX: {code.upper()}")
    print(f"RGB: rgb({rgb[0]}, {rgb[1]}, {rgb[2]})")
    print(f"HSL: hsl({h}°, {s}%, {l}%)")

if __name__ == "__main__":
    main()
