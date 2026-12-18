# Leonel Estrada
# CIS261
# WK10 VIBE Coding

"""
Student Grade Calculator

DATA STRUCTURE: Option B - a Student class is used for the student records.
"""

import os
import sys


GRADE_FILE = "student_grades.txt"


class Student:
    def __init__(self, name, student_id, test1, test2, test3):
        self.name = name
        self.id = student_id
        self.test1 = float(test1)
        self.test2 = float(test2)
        self.test3 = float(test3)
        self.average = calculate_average(self.test1, self.test2, self.test3)
        self.grade = calculate_letter_grade(self.average)

    def to_line(self):
        return (
            f"{self.name}|{self.id}|{self.test1:.2f}|{self.test2:.2f}|"
            f"{self.test3:.2f}|{self.average:.2f}|{self.grade}"
        )


def calculate_average(test1, test2, test3):
    """Return the average of three test scores."""
    return (float(test1) + float(test2) + float(test3)) / 3.0


def calculate_letter_grade(average):
    """Return the letter grade for an average score."""
    average = float(average)
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def get_score(prompt):
    """Prompt until the user enters a valid score from 0 through 100."""
    while True:
        entry = input(prompt).strip()
        try:
            score = float(entry)
            if 0 <= score <= 100:
                return score
            print("Error: The score must be between 0 and 100.")
        except ValueError:
            print("Error: Please enter a numeric score.")


def load_students(filename=GRADE_FILE):
    """Load student records from a pipe-delimited file."""
    students = []
    if not os.path.exists(filename):
        print(f"No existing grade file found ({filename}). Starting with an empty list.")
        return students

    try:
        with open(filename, "r", encoding="utf-8") as grade_file:
            for line_number, line in enumerate(grade_file, start=1):
                line = line.strip()
                if not line:
                    continue
                fields = line.split("|")
                if len(fields) != 7:
                    print(
                        f"Warning: Skipping invalid record on line {line_number} "
                        f"(expected 7 fields)."
                    )
                    continue
                try:
                    name, student_id, test1, test2, test3, saved_average, saved_grade = fields
                    student = Student(name, student_id, test1, test2, test3)

                    # Recalculate these values so records are always consistent.
                    student.average = calculate_average(student.test1, student.test2, student.test3)
                    student.grade = calculate_letter_grade(student.average)
                    students.append(student)
                except (TypeError, ValueError):
                    print(
                        f"Warning: Skipping invalid numeric record on line {line_number}."
                    )
        print(f"Loaded {len(students)} student record(s) from {filename}.")
    except OSError as error:
        print(f"Error: Could not read {filename}: {error}")
    return students


def save_students(students, filename=GRADE_FILE):
    """Save all student records in pipe-delimited format."""
    try:
        with open(filename, "w", encoding="utf-8") as grade_file:
            for student in students:
                grade_file.write(
                    f"{student.name}|{student.id}|{student.test1:.2f}|"
                    f"{student.test2:.2f}|{student.test3:.2f}|"
                    f"{student.average:.2f}|{student.grade}\n"
                )
        print(f"Saved {len(students)} student record(s) to {filename}.")
        return True
    except OSError as error:
        print(f"Error: Could not save {filename}: {error}")
        return False


def add_student(students):
    """Prompt for and add a new student record."""
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()

    if not name:
        print("Error: Student name cannot be empty.")
        return None
    if not student_id:
        print("Error: Student ID cannot be empty.")
        return None

    test1 = get_score("Enter Test 1 score: ")
    test2 = get_score("Enter Test 2 score: ")
    test3 = get_score("Enter Test 3 score: ")

    student = Student(name, student_id, test1, test2, test3)
    students.append(student)
    print(
        f"Added {student.name} (ID: {student.id}) - "
        f"Average: {student.average:.2f}, Grade: {student.grade}"
    )
    return student


def display_all_students(students):
    """Display all student records in a formatted table."""
    if not students:
        print("No student records to display.")
        return

    print(
        "\n"
        f"{'Name':<20}{'ID':<15}{'Test 1':>10}{'Test 2':>10}"
        f"{'Test 3':>10}{'Average':>12}{'Grade':>8}"
    )
    print("-" * 85)
    for student in students:
        print(
            f"{student.name:<20}{student.id:<15}{student.test1:>10.2f}"
            f"{student.test2:>10.2f}{student.test3:>10.2f}"
            f"{student.average:>12.2f}{student.grade:>8}"
        )


def calculate_class_statistics(students):
    """Calculate and return highest, lowest, and class averages."""
    if not students:
        return None
    averages = [student.average for student in students]
    return max(averages), min(averages), sum(averages) / len(averages)


def display_class_statistics(students):
    """Display class average statistics."""
    statistics = calculate_class_statistics(students)
    if statistics is None:
        print("No student records available for statistics.")
        return

    highest, lowest, class_average = statistics
    print(f"\nHighest Average: {highest:.2f}")
    print(f"Lowest Average:  {lowest:.2f}")
    print(f"Class Average:   {class_average:.2f}")


def search_student(students, name=None):
    """Search student records by name, case-insensitively."""
    if name is None:
        name = input("Enter the student name to search: ").strip()
    if not name:
        print("Error: Search name cannot be empty.")
        return []

    matches = [
        student
        for student in students
        if name.casefold() in student.name.casefold()
    ]
    if not matches:
        print(f"No student found matching '{name}'.")
        return matches

    print(f"\nFound {len(matches)} matching student(s):")
    display_all_students(matches)
    return matches


def esc_pressed():
    """Return True if an ESC key is currently available in an interactive terminal."""
    if not sys.stdin.isatty():
        return False

    if os.name == "nt":
        import msvcrt

        return msvcrt.kbhit() and msvcrt.getwch() == "\x1b"

    try:
        import termios
        import tty
        import select

        if not select.select([sys.stdin], [], [], 0)[0]:
            return False
        old_settings = termios.tcgetattr(sys.stdin)
        try:
            tty.setraw(sys.stdin.fileno())
            key = os.read(sys.stdin.fileno(), 1)
        finally:
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
        return key == b"\x1b"
    except (OSError, ImportError, termios.error):
        return False


def print_menu():
    print(
        "\nStudent Grade Calculator\n"
        "1. Add a student\n"
        "2. Display all students\n"
        "3. Display class statistics\n"
        "4. Search for a student by name\n"
        "5. Save records\n"
        "6. Exit\n"
    )


def main():
    students = load_students()

    while True:
        print_menu()
        if esc_pressed():
            print("\nESC detected. Exiting program.")
            save_students(students)
            break

        try:
            choice = input("Enter choice (or press ESC): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting program.")
            save_students(students)
            break

        if choice == "\x1b":
            print("Exiting program.")
            save_students(students)
            break

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_all_students(students)
        elif choice == "3":
            display_class_statistics(students)
        elif choice == "4":
            search_student(students)
        elif choice == "5":
            save_students(students)
        elif choice == "6":
            print("Exiting program.")
            save_students(students)
            break
        else:
            print("Error: Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
