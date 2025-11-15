student_scores = {"Harry": 88, "Ron": 78, "Hermione": 95, "Draco": 75, "Neville": 60}


# - Scores 91 - 100: Grade = "Outstanding"

# - Scores 81 - 90: Grade = "Exceeds Expectations"

# - Scores 71 - 80: Grade = "Acceptable"

# - Scores 70 or lower: Grade = "Fail"
student_grades = {}

for k in student_scores:
    if student_scores[k] >= 91:
        student_grades[k] = "Outstanding"
    elif student_scores[k] >= 81:
        student_grades[k] = "Exceeds Expectations"
    elif student_scores[k] >= 71:
        student_grades[k] = "Acceptable"
    else:
        student_grades[k] = "Fail"
