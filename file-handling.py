import os

filename = "level1.txt"
subjects = ["Math", "Programming", "Networks", "Cybersecurity"]


def add_student():
    name = input("Enter student name: ").strip()
    key = name.lower()

    records = load_records()

    if key in records:
        print("\nA student with this name already exists.\n")
        return

    grades = {}
    for subject in subjects:
        while True:
            try:
                grade = float(input(f"- {subject}: "))
                if 0 <= grade <= 100:
                    grades[subject] = grade
                    break
                print("Error: grade must be 0–100.")
            except ValueError:
                print("Invalid number.")

    total = sum(grades.values())
    avg = total / len(subjects)

    records[key] = {
        "Student Name": name,
        **grades,
        "Total": total,
        "Average": avg
    }

    save_records(records)
    print("\nStudent added successfully.\n")


def view_students():
    if not os.path.exists(filename):
        print("No records found.\n")
        return

    with open(filename, "r") as file:
        content = file.read().strip()

    if not content:
        print("The file is empty.\n")
        return

    print(content + "\n")


def search_student():
    name = input("Enter student name to search: ").strip().lower()
    records = load_records()

    matches = [r for k, r in records.items() if k.startswith(name)]

    if not matches:
        print("Student not found.\n")
        return

    for i, student in enumerate(matches, start=1):
        print(f"--- Student {i} ---")
        for k, v in student.items():
            print(f"{k}: {v}")
        print("")


def delete_student():
    name = input("Enter student name to delete: ").strip().lower()
    records = load_records()

    if name not in records:
        print("Student not found.\n")
        return

    del records[name]
    save_records(records)
    print("Student deleted successfully.\n")


def update_student():
    name = input("Enter student name to update: ").strip().lower()
    records = load_records()

    if name not in records:
        print("Student not found.\n")
        return

    print("\nEnter new grades:")
    grades = {}
    for subject in subjects:
        while True:
            try:
                grade = float(input(f"- {subject}: "))
                if 0 <= grade <= 100:
                    grades[subject] = grade
                    break
                print("Error: grade must be 0–100.")
            except ValueError:
                print("Invalid number.")

    total = sum(grades.values())
    avg = total / len(subjects)

    records[name] = {
        "Student Name": records[name]["Student Name"],
        **grades,
        "Total": total,
        "Average": avg
    }

    save_records(records)
    print("Student updated successfully.\n")

def load_records():
    if not os.path.exists(filename):
        return {}

    records = {}
    current = {}

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if line.startswith("=== Student"):
                current = {}
                continue

            if line.startswith("==================="):
                if current and "Student Name" in current:
                    key = current["Student Name"].lower()
                    for s in subjects:
                        current[s] = float(current[s])
                    current["Total"] = float(current["Total"])
                    current["Average"] = float(current["Average"])
                    records[key] = current
                continue

            if ": " in line:
                k, v = line.split(": ", 1)
                current[k] = v

    return records


def save_records(records):
    with open(filename, "w") as file:
        for r in records.values():
            file.write("=== Student Academic Record ===\n")
            file.write(f"Student Name: {r['Student Name']}\n")
            for s in subjects:
                file.write(f"{s}: {r[s]}\n")
            file.write(f"Total: {r['Total']}\n")
            file.write(f"Average: {r['Average']:.2f}\n")
            file.write("===============================\n\n")


def menu():
    while True:
        print("===== LEVEL One : STUDENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        print("===================================\n")

        choice = input("Choose an option: ").strip()

        match choice:
            case "1": add_student()
            case "2": view_students()
            case "3": search_student()
            case "4": update_student()
            case "5": delete_student()
            case "6":
                print("Goodbye!")
                break
            case _:
                print("Invalid choice, try again.\n")


menu()
