"""
Project 141: Academic Grade Point Average (GPA) Calculator
Concepts: weighted averages, letter grade mapping, data entry loops.
"""
GRADE_POINTS = {
    "A+": 4.0, "A": 4.0, "A-": 3.7,
    "B+": 3.3, "B": 3.0, "B-": 2.7,
    "C+": 2.3, "C": 2.0, "C-": 1.7,
    "D": 1.0, "F": 0.0
}

def main():
    print("=== COLLEGE GPA CALCULATOR ===")
    courses = []

    while True:
        c_name = input("\nCourse name (or 'done'): ").strip()
        if c_name.lower() == 'done': break
        grade = input("Letter grade (A+, A, B, C, etc.): ").strip().upper()
        if grade not in GRADE_POINTS:
            print("Invalid letter grade.")
            continue
        credits = float(input("Credit hours (e.g., 3.0): "))
        courses.append({"name": c_name, "grade": grade, "credits": credits, "points": GRADE_POINTS[grade]})

    if not courses:
        print("No courses entered.")
        return

    total_credits = sum(c["credits"] for c in courses)
    total_points = sum(c["credits"] * c["points"] for c in courses)
    gpa = total_points / total_credits if total_credits > 0 else 0.0

    print("\n" + "=" * 45)
    print("             ACADEMIC TRANSCRIPT         ")
    print("=" * 45)
    for c in courses:
        print(f"{c['name']:<20} | {c['grade']:<3} | {c['credits']:>4.1f} cr | {c['points'] * c['credits']:>5.2f} pts")
    print("-" * 45)
    print(f"Total Credits: {total_credits:.1f}")
    print(f"Cumulative GPA: {gpa:.2f} / 4.00")
    print("=" * 45)

if __name__ == "__main__":
    main()
