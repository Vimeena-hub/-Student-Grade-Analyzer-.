# Student Grade Analyzer Using Python

def get_grade_and_status(average_score):
    """Determine grade and pass/fail status based on average score."""
    if average_score >= 90:
        grade = "A+"
        status = "PASS"
    elif average_score >= 80:
        grade = "A"
        status = "PASS"
    elif average_score >= 70:
        grade = "B"
        status = "PASS"
    elif average_score >= 60:
        grade = "C"
        status = "PASS"
    elif average_score >= 50:
        grade = "D"
        status = "PASS"
    else:
        grade = "F"
        status = "FAIL"
    return grade, status


def calculate_student_performance(marks_list):
    """Calculate total marks, average marks, grade, and pass/fail status."""
    total_marks = sum(marks_list)
    subject_count = len(marks_list)
    average_marks = total_marks / subject_count if subject_count > 0 else 0.0
    grade, status = get_grade_and_status(average_marks)

    return {
        "marks": marks_list,
        "total": total_marks,
        "average": round(average_marks, 2),
        "grade": grade,
        "status": status,
    }


def display_performance_report(student_records):
    """Display formatted academic performance report for all students."""
    print("\n" + "=" * 55)
    print("           STUDENT GRADE ANALYZER REPORT")
    print("=" * 55)

    if not student_records:
        print("No student records available to display.")
        print("=" * 55)
        return

    for student_name, report in student_records.items():
        print(f"Student Name : {student_name}")
        print(f"Marks List   : {report['marks']}")
        print(f"Total Marks  : {report['total']}")
        print(f"Average Mark : {report['average']}")
        print(f"Grade        : {report['grade']}")
        print(f"Status       : {report['status']}")
        print("-" * 55)


def collect_student_data():
    """Collect student names and marks using loops, lists, and dictionaries."""
    student_records = {}  # Dictionary storing each student's performance report

    while True:
        try:
            num_students = int(input("Enter the number of students to analyze: "))
            if num_students <= 0:
                print("Please enter a positive number greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a valid integer for number of students.")

    for i in range(1, num_students + 1):
        print(f"\n--- Entering Details for Student {i} ---")
        while True:
            student_name = input("Enter student name: ").strip()
            if student_name:
                break
            print("Student name cannot be empty. Please try again.")

        while True:
            try:
                num_subjects = int(input(f"Enter number of subjects for {student_name}: "))
                if num_subjects <= 0:
                    print("Number of subjects must be at least 1.")
                    continue
                break
            except ValueError:
                print("Invalid input! Please enter a valid integer for subjects.")

        marks_list = []  # List storing subject marks for the current student
        for j in range(1, num_subjects + 1):
            while True:
                try:
                    mark = float(input(f"Enter mark for Subject {j} (0 - 100): "))
                    if 0 <= mark <= 100:
                        marks_list.append(mark)
                        break
                    else:
                        print("Mark must be between 0 and 100.")
                except ValueError:
                    print("Invalid input! Please enter a numeric mark.")

        student_records[student_name] = calculate_student_performance(marks_list)

    return student_records


def main():
    """Main entry point of the Student Grade Analyzer application."""
    print("Welcome to the Student Grade Analyzer!")
    records = collect_student_data()
    display_performance_report(records)


if __name__ == "__main__":
    main()