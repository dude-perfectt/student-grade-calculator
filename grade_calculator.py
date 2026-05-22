import math
from typing import List, Dict

def get_grade_letter(percentage: float) -> str:
    if percentage >= 90: return "A+"
    elif percentage >= 80: return "A"
    elif percentage >= 70: return "B"
    elif percentage >= 60: return "C"
    elif percentage >= 50: return "D"
    else: return "F"

def get_gpa(percentage: float) -> float:
    if percentage >= 90: return 10.0
    elif percentage >= 80: return 9.0
    elif percentage >= 70: return 8.0
    elif percentage >= 60: return 7.0
    elif percentage >= 50: return 6.0
    else: return 0.0

def calculate_weighted_grade(subjects: List[Dict]) -> Dict:
    total_weight = sum(s["weight"] for s in subjects)
    weighted_sum = sum(s["marks"] / s["max_marks"] * 100 * s["weight"] for s in subjects)
    weighted_avg = weighted_sum / total_weight if total_weight > 0 else 0
    return {
        "weighted_average": round(weighted_avg, 2),
        "grade": get_grade_letter(weighted_avg),
        "gpa": get_gpa(weighted_avg)
    }

def simple_average(subjects: List[Dict]) -> Dict:
    if not subjects: return {}
    total = sum(s["marks"] / s["max_marks"] * 100 for s in subjects)
    avg = total / len(subjects)
    return {
        "average": round(avg, 2),
        "grade": get_grade_letter(avg),
        "gpa": get_gpa(avg)
    }

def print_report(student_name: str, subjects: List[Dict]):
    print(f"\n{'='*55}")
    print(f"  GRADE REPORT — {student_name.upper()}")
    print(f"{'='*55}")
    print(f"{'Subject':<20} {'Marks':>8} {'Max':>6} {'%':>7} {'Grade':>6}")
    print(f"{'-'*55}")
    for s in subjects:
        pct = s["marks"] / s["max_marks"] * 100
        print(f"{s['name']:<20} {s['marks']:>8.1f} {s['max_marks']:>6.1f} {pct:>6.1f}% {get_grade_letter(pct):>6}")
    print(f"{'='*55}")
    result = simple_average(subjects)
    weighted = calculate_weighted_grade(subjects)
    print(f"  Simple Average  : {result['average']}%  →  {result['grade']}  (GPA: {result['gpa']})")
    print(f"  Weighted Average: {weighted['weighted_average']}%  →  {weighted['grade']}  (GPA: {weighted['gpa']})")
    print(f"{'='*55}\n")

def interactive_mode():
    print("\n🎓 Student Grade Calculator")
    print("-" * 35)
    name = input("Enter student name: ").strip() or "Student"
    subjects = []
    print("Enter subject details (leave name blank to finish):\n")
    while True:
        sub_name = input("  Subject name: ").strip()
        if not sub_name:
            break
        try:
            max_marks = float(input(f"  Max marks for {sub_name}: "))
            marks = float(input(f"  Marks obtained: "))
            weight = float(input(f"  Weight/credit hours (default 1): ") or 1)
            subjects.append({"name": sub_name, "marks": marks, "max_marks": max_marks, "weight": weight})
            print()
        except ValueError:
            print("  Invalid input, skipping subject.\n")
    if subjects:
        print_report(name, subjects)
    else:
        print("No subjects entered.")

def demo_mode():
    demo_subjects = [
        {"name": "Mathematics",   "marks": 88, "max_marks": 100, "weight": 4},
        {"name": "Physics",       "marks": 74, "max_marks": 100, "weight": 4},
        {"name": "Chemistry",     "marks": 81, "max_marks": 100, "weight": 4},
        {"name": "English",       "marks": 92, "max_marks": 100, "weight": 2},
        {"name": "Computer Sci.", "marks": 95, "max_marks": 100, "weight": 4},
    ]
    print_report("Ravi Kumar", demo_subjects)

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo_mode()
    else:
        interactive_mode()
