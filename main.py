import json
import os


DATA_FILE = "student.json"

SUBJECTS = [
    "Python",
    "Mathematics",
    "DBMS",
    "Operating System",
    "English"
]


# -------------------- FILE HANDLING --------------------

def load_students():
    """Load students from JSON file."""

    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        return []

    except (json.JSONDecodeError, OSError):
        return []


def save_students(students):
    """Save students to JSON file."""

    try:
        with open(DATA_FILE, "w") as file:
            json.dump(students, file, indent=4)

        return True

    except OSError:
        return False


# -------------------- CALCULATIONS --------------------

def calculate_total(marks):
    """Calculate total marks."""

    return sum(marks.values())


def calculate_percentage(marks):
    """Calculate percentage."""

    total = calculate_total(marks)
    return total / len(SUBJECTS)


def calculate_grade(percentage):
    """Calculate grade according to percentage."""

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    elif percentage >= 40:
        return "E"
    else:
        return "F"


def calculate_result(marks):
    """Check whether student has passed or failed."""

    for mark in marks.values():
        if mark < 40:
            return "FAIL"

    return "PASS"


# -------------------- INPUT VALIDATION --------------------

def get_valid_marks(subject):
    """Get valid marks between 0 and 100."""

    while True:
        try:
            marks = float(input(f"Enter marks for {subject} (0-100): "))

            if 0 <= marks <= 100:
                return marks

            print("Marks must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


# -------------------- ADD STUDENT --------------------

def add_student(students):
    """Add a new student."""

    print("\n" + "=" * 55)
    print("                    ADD STUDENT")
    print("=" * 55)

    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    roll_no = input("Enter roll number: ").strip()

    if not roll_no:
        print("Roll number cannot be empty.")
        return

    for student in students:
        if student["roll_no"].lower() == roll_no.lower():
            print("This roll number already exists.")
            return

    branch = input("Enter branch: ").strip()

    if not branch:
        print("Branch cannot be empty.")
        return

    semester = input("Enter semester: ").strip()

    if not semester:
        print("Semester cannot be empty.")
        return

    print("\nEnter marks for all subjects:")

    marks = {}

    for subject in SUBJECTS:
        marks[subject] = get_valid_marks(subject)

    student = {
        "name": name,
        "roll_no": roll_no,
        "branch": branch,
        "semester": semester,
        "marks": marks
    }

    students.append(student)

    if save_students(students):
        print("\nStudent added successfully!")
    else:
        print("\nError: Student could not be saved.")


# -------------------- DISPLAY RESULT --------------------

def display_student(student):
    """Display complete student result."""

    marks = student["marks"]

    total = calculate_total(marks)
    percentage = calculate_percentage(marks)
    grade = calculate_grade(percentage)
    result = calculate_result(marks)

    print("\n" + "=" * 55)
    print("                 STUDENT RESULT")
    print("=" * 55)

    print(f"Name       : {student['name']}")
    print(f"Roll No    : {student['roll_no']}")
    print(f"Branch     : {student['branch']}")
    print(f"Semester   : {student['semester']}")

    print("-" * 55)
    print(f"{'Subject':<25}{'Marks':>10}")
    print("-" * 55)

    for subject in SUBJECTS:
        print(f"{subject:<25}{marks[subject]:>10.1f}")

    print("-" * 55)

    print(f"Total      : {total:.1f} / 500")
    print(f"Percentage : {percentage:.2f}%")
    print(f"Grade      : {grade}")
    print(f"Result     : {result}")

    print("=" * 55)


# -------------------- VIEW ALL STUDENTS --------------------

def view_all_students(students):
    """Display all students."""

    if not students:
        print("\nNo student records found.")
        return

    print("\n" + "=" * 75)
    print("                         ALL STUDENTS")
    print("=" * 75)

    print(
        f"{'Roll No':<12}"
        f"{'Name':<25}"
        f"{'Percentage':<15}"
        f"{'Grade':<10}"
        f"{'Result':<10}"
    )

    print("-" * 75)

    for student in students:
        percentage = calculate_percentage(student["marks"])
        grade = calculate_grade(percentage)
        result = calculate_result(student["marks"])

        print(
            f"{student['roll_no']:<12}"
            f"{student['name'][:23]:<25}"
            f"{percentage:<15.2f}"
            f"{grade:<10}"
            f"{result:<10}"
        )

    print("=" * 75)


# -------------------- SEARCH STUDENT --------------------

def search_student(students):
    """Search student using roll number."""

    print("\n" + "=" * 55)
    print("                  SEARCH STUDENT")
    print("=" * 55)

    roll_no = input("Enter roll number: ").strip()

    for student in students:
        if student["roll_no"].lower() == roll_no.lower():
            display_student(student)
            return

    print("\nStudent with this roll number was not found.")


# -------------------- UPDATE RESULT --------------------

def update_result(students):
    """Update marks of an existing student."""

    print("\n" + "=" * 55)
    print("                  UPDATE RESULT")
    print("=" * 55)

    roll_no = input("Enter roll number: ").strip()

    for student in students:

        if student["roll_no"].lower() == roll_no.lower():

            print(f"\nStudent found: {student['name']}")
            print("\nEnter new marks:")

            marks = {}

            for subject in SUBJECTS:
                marks[subject] = get_valid_marks(subject)

            student["marks"] = marks

            if save_students(students):
                print("\nResult updated successfully!")
            else:
                print("\nError: Result could not be updated.")

            return

    print("\nStudent with this roll number was not found.")


# -------------------- DELETE STUDENT --------------------

def delete_student(students):
    """Delete a student."""

    print("\n" + "=" * 55)
    print("                  DELETE STUDENT")
    print("=" * 55)

    roll_no = input("Enter roll number: ").strip()

    for student in students:

        if student["roll_no"].lower() == roll_no.lower():

            print(f"\nStudent found: {student['name']}")

            confirmation = input(
                "Are you sure you want to delete this student? (y/n): "
            ).strip().lower()

            if confirmation == "y":

                students.remove(student)

                if save_students(students):
                    print("\nStudent deleted successfully!")
                else:
                    print("\nError: Student could not be deleted.")

            else:
                print("\nDelete operation cancelled.")

            return

    print("\nStudent with this roll number was not found.")


# -------------------- MAIN MENU --------------------

def show_menu():
    """Display main menu."""

    print("\n")
    print("=" * 55)
    print("          STUDENT RESULT MANAGEMENT SYSTEM")
    print("=" * 55)
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Result")
    print("5. Delete Student")
    print("6. Exit")
    print("=" * 55)


def main():
    """Main function of the application."""

    students = load_students()

    while True:

        show_menu()

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_all_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_result(students)

        elif choice == "5":
            delete_student(students)

        elif choice == "6":
            print("\nThank you for using Student Result Management System!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please enter a number from 1 to 6.")


# -------------------- PROGRAM START --------------------

if __name__ == "__main__":
    main()