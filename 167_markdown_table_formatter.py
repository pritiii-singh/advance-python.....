"""
Project 167: Markdown Table Auto-Aligner
Concepts: string splitting, max column width calculation, padding format strings.
"""
RAW_DATA = """Name | Role | City | Years
Alice | Engineer | San Francisco | 5
Bob | Product Lead | New York | 8
Charlie | UX Designer | Austin | 3"""

def format_table(raw_text):
    rows = [line.split("|") for line in raw_text.strip().splitlines()]
    rows = [[col.strip() for col in r] for r in rows]

    num_cols = len(rows[0])
    widths = [max(len(r[c]) for r in rows) for c in range(num_cols)]

    header = "| " + " | ".join(f"{rows[0][c]:<{widths[c]}}" for c in range(num_cols)) + " |"
    separator = "|-" + "-|-".join("-" * widths[c] for c in range(num_cols)) + "-|"
    body = ["| " + " | ".join(f"{r[c]:<{widths[c]}}" for c in range(num_cols)) + " |" for r in rows[1:]]

    return "\n".join([header, separator] + body)

def main():
    print("=== MARKDOWN TABLE FORMATTER ===")
    print("Raw input data:")
    print(RAW_DATA)
    print("\nFormatted Markdown Table:")
    print(format_table(RAW_DATA))

if __name__ == "__main__":
    main()
