"""
Project 137: Lightweight Markdown to HTML Converter
Concepts: regular expressions, string parsing, HTML tag wrapping.
"""
import re

def markdown_to_html(md_text):
    html_lines = []
    lines = md_text.splitlines()

    for line in lines:
        # Headers
        if line.startswith("### "):
            line = f"<h3>{line[4:]}</h3>"
        elif line.startswith("## "):
            line = f"<h2>{line[3:]}</h2>"
        elif line.startswith("# "):
            line = f"<h1>{line[2:]}</h1>"
        # Bullet list items
        elif line.startswith("- "):
            line = f"<li>{line[2:]}</li>"
        else:
            if line.strip():
                line = f"<p>{line}</p>"

        # Bold: **bold**
        line = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", line)
        # Italics: *italic*
        line = re.sub(r"\*(.*?)\*", r"<em>\1</em>", line)
        # Inline code: `code`
        line = re.sub(r"`(.*?)`", r"<code>\1</code>", line)

        html_lines.append(line)

    return "\n".join(html_lines)

def main():
    sample_md = """# Welcome to Antigravity
## Subheading
This is a **bold** paragraph with some *italic* style and `inline_code()`.
- Feature One
- Feature Two
"""
    print("=== MARKDOWN TO HTML CONVERTER ===")
    print("Input Markdown:")
    print("-" * 35)
    print(sample_md)
    print("-" * 35)

    converted = markdown_to_html(sample_md)
    print("Generated HTML Output:")
    print("-" * 35)
    print(converted)
    print("-" * 35)

if __name__ == "__main__":
    main()
