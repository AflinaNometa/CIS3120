"""
CIS3120 - Student Grade Calculator
This program calculates the average grade
and determines the final letter grade.
"""

def calculate_average(grades):
    return sum(grades) / len(grades)


def get_letter_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


def main():
    print("=== CIS3120 Grade Calculator ===")

    student_name = input("Enter student name: ")
    grades = []

    for i in range(3):
        grade = float(input(f"Enter grade {i+1}: "))
        grades.append(grade)

    average = calculate_average(grades)
    letter = get_letter_grade(average)

    print("\n--- Result ---")
    print("Student:", student_name)
    print("Average:", round(average, 2))
    print("Final Grade:", letter)


if __name__ == "__main__":
    main()
