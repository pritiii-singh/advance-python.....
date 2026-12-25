"""
Project 187: HTML Tag Stripper & Text Extractor
Concepts: html.parser.HTMLParser, event callbacks, link harvesting.
"""
from html.parser import HTMLParser

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text_parts = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            for k, v in attrs:
                if k == "href":
                    self.links.append(v)

    def handle_data(self, data):
        clean = data.strip()
        if clean:
            self.text_parts.append(clean)

def main():
    raw_html = '<div class="main"><h1>Title</h1><p>Visit <a href="https://python.org">Python Official</a> for details.</p></div>'
    parser = TextExtractor()
    parser.feed(raw_html)

    print("=== HTML TAG STRIPPER & LINK EXTRACTOR ===")
    print("Extracted Clean Text:")
    print(" ".join(parser.text_parts))
    print("\nExtracted Hyperlinks:")
    for link in parser.links:
        print(f" • {link}")

if __name__ == "__main__":
    main()
