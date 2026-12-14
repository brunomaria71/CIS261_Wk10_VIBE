#Maria Bruno
#CIS261
#VIBE Coding

FILE_NAME = "students.txt"


def calculate_average(test1, test2, test3):
    """Return the average of the three test scores."""
    return (test1 + test2 + test3) / 3


def determine_grade(average):
    """Return the letter grade: A=90-100, B=80-89, C=70-79, D=60-69, F=below 60."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def get_valid_score(prompt):
    """Prompt until the user enters a valid score between 0 and 100."""
    while True:
        try:
            score = float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if 0 <= score <= 100:
            return score
        print("Score must be between 0 and 100.")


def get_student_info():
    """Prompt for one student's info and return a complete record dictionary."""
    name = input("Enter student name: ").strip()
    while not name:
        name = input("Name cannot be blank. Enter student name: ").strip()

    student_id = input("Enter student ID: ").strip()
    while not student_id:
        student_id = input("ID cannot be blank. Enter student ID: ").strip()

    test1 = get_valid_score("Enter Test 1 score: ")
    test2 = get_valid_score("Enter Test 2 score: ")
    test3 = get_valid_score("Enter Test 3 score: ")

    average = calculate_average(test1, test2, test3)
    grade = determine_grade(average)

    return {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade,
    }


def add_students(students):
    """Allow the user to enter multiple students before returning to the menu."""
    while True:
        record = get_student_info()
        students.append(record)
        print(f"Student {record['name']} (ID: {record['id']}) added. "
              f"Average: {record['average']:.2f}, Grade: {record['grade']}")
        again = input("Add another student? (y/n): ").strip().lower()
        if again != "y":
            break


def display_students(students):
    """Display every student record with scores formatted to 2 decimal places."""
    if not students:
        print("No student records to display.")
        return
    print("\n----- All Student Records -----")
    for record in students:
        print(f"Name:    {record['name']}")
        print(f"ID:      {record['id']}")
        print(f"Test 1:  {record['test1']:.2f}")
        print(f"Test 2:  {record['test2']:.2f}")
        print(f"Test 3:  {record['test3']:.2f}")
        print(f"Average: {record['average']:.2f}")
        print(f"Grade:   {record['grade']}")
        print("-" * 31)


def save_students(students):
    """Save all records to the file in pipe-delimited format."""
    if not students:
        print("No student records to save.")
        return
    try:
        with open(FILE_NAME, "w") as file:
            for record in students:
                file.write(f"{record['name']}|{record['id']}|"
                           f"{record['test1']:.2f}|{record['test2']:.2f}|"
                           f"{record['test3']:.2f}|{record['average']:.2f}|"
                           f"{record['grade']}\n")
        print(f"{len(students)} record(s) saved to {FILE_NAME}.")
    except OSError as error:
        print(f"Error saving file: {error}")


def load_students(students):
    """Load records from the pipe-delimited file into the list."""
    try:
        with open(FILE_NAME, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(f"File {FILE_NAME} not found. Nothing loaded.")
        return
    except OSError as error:
        print(f"Error reading file: {error}")
        return

    students.clear()
    for line in lines:
        line = line.strip()
        if not line:
            continue
        parts = line.split("|")
        if len(parts) != 7:
            print(f"Skipping badly formatted line: {line}")
            continue
        try:
            students.append({
                "name": parts[0],
                "id": parts[1],
                "test1": float(parts[2]),
                "test2": float(parts[3]),
                "test3": float(parts[4]),
                "average": float(parts[5]),
                "grade": parts[6],
            })
        except ValueError:
            print(f"Skipping line with invalid scores: {line}")
    print(f"{len(students)} record(s) loaded from {FILE_NAME}.")


def main():
    students = []
    while True:
        print("\n===== Student Records Manager =====")
        print("1. Add students")
        print("2. Display all students")
        print("3. Save records to file")
        print("4. Load records from file")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_students(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            save_students(students)
        elif choice == "4":
            load_students(students)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-5.")


if __name__ == "__main__":
    main()
