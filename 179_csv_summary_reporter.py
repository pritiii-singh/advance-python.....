"""
Project 179: CSV Parser & Summary Reporter
Concepts: csv module, float conversion, min/max/average aggregation.
"""
import csv
import io

CSV_DATA = """Student,Math,Science,English
Emma,92,88,95
Liam,78,85,80
Sophia,95,94,92
Noah,65,70,68
Olivia,88,90,84"""

def main():
    print("=== CSV SUMMARY REPORTER ===")
    reader = csv.DictReader(io.StringIO(CSV_DATA.strip()))
    rows = list(reader)

    subjects = ["Math", "Science", "English"]
    print(f"Total Records: {len(rows)}\n")

    for sub in subjects:
        scores = [float(r[sub]) for r in rows]
        avg = sum(scores) / len(scores)
        print(f"Subject: {sub:<8} | Avg: {avg:5.1f} | Min: {min(scores):5.1f} | Max: {max(scores):5.1f}")

if __name__ == "__main__":
    main()
