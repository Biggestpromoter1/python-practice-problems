"""
Problem 1: Grade Calculator

A teacher needs to process student exam scores.
Calculate averages, assign grades, and generate a report.

Start with the provided student data and build from there.
"""

students = {
    "Alice": [85, 92, 78],
    "Bob": [45, 55, 60],
    "Charlie": [95, 88, 92],
    "Diana": [70, 75, 72],
    "Eve": [58, 62, 65]
}


# Your code here
# Think about:
# - How do you calculate an average?
# - How do you determine a letter grade from a number?
# - What makes a useful report?
# - How can you avoid repeating the same logic?

students = {
    "Alice": [85, 92, 78],
    "Bob": [45, 55, 60],
    "Charlie": [95, 88, 92],
    "Diana": [70, 75, 72],
    "Eve": [58, 62, 65]
}

def calculate_average(exam_scores):
    return sum(exam_scores) / len(exam_scores)

def assign_grade(average_score):
    if average_score >= 90:
        return 'A'
    elif average_score >= 80:
        return 'B'
    elif average_score >= 70:
        return 'C'
    elif average_score >= 60:
        return 'D'
    else:
        return 'F'
    
print("Students Report")
for Name,exam_scores in students.items():
    average_score = calculate_average(exam_scores)
    grade = assign_grade(average_score)

    print(f"Name",{Name})
    print(f"Exam Scores: {exam_scores}")
    print(f"Average Score: {average_score:.2f}")
    print(f"Grade: {grade}")
