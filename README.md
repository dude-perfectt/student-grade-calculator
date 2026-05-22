# 🎓 Student Grade Calculator

A Python tool to calculate student grades with support for weighted subjects, GPA calculation, and detailed report generation.

## Features
- 📊 Simple and weighted average calculation
- 🔤 Letter grade (A+, A, B, C, D, F) assignment
- 🎯 GPA calculation (10-point scale)
- 📋 Clean formatted report output
- 🖥️ Interactive CLI mode

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/student-grade-calculator.git
cd student-grade-calculator
python grade_calculator.py
```

## Usage

**Interactive mode:**
```bash
python grade_calculator.py
```

**Demo mode (see sample output):**
```bash
python grade_calculator.py demo
```

## Sample Output

```
=======================================================
  GRADE REPORT — RAVI KUMAR
=======================================================
Subject              Marks    Max       %  Grade
-------------------------------------------------------
Mathematics           88.0  100.0   88.0%      A
Physics               74.0  100.0   74.0%      B
Chemistry             81.0  100.0   81.0%      A
English               92.0  100.0   92.0%     A+
Computer Sci.         95.0  100.0   95.0%     A+
=======================================================
  Simple Average  : 86.0%  →  A  (GPA: 9.0)
  Weighted Average: 86.0%  →  A  (GPA: 9.0)
=======================================================
```

## Grade Scale
| Marks | Grade | GPA |
|-------|-------|-----|
| 90–100 | A+ | 10.0 |
| 80–89 | A | 9.0 |
| 70–79 | B | 8.0 |
| 60–69 | C | 7.0 |
| 50–59 | D | 6.0 |
| < 50 | F | 0.0 |

## Tech Stack
- Python 3.x (zero dependencies)

## License
MIT
