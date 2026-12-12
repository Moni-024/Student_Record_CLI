import csv
import os

FILE_NAME = "students.csv"

# -------------------------------
# Load existing data
# -------------------------------
def load_students():
    students = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                students.append(row)
    return students

# -------------------------------
# Save data to file
# -------------------------------
def save_students(students):
    with open(FILE_NAME, mode='w', newline='') as file:
        fieldnames = ["ID", "Name", "Age", "Course"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)

# -------------------------------
# Add student
# -------------------------------
def add_student(students):
    print("\n--- Add Student ---")
    student = {
        "ID": input("Enter ID: "),
        "Name": input("Enter Name: "),
        "Age": input("Enter Age: "),
        "Course": input("Enter Course: ")
    }
    students.append(student)
    save_students(students)
    print("✅ Student added successfully!")

# -------------------------------
# View students
# -------------------------------
def view_students(students):
    print("\n--- Student List ---")
    if not students:
        print("No records found.")
        return
    for s in students:
        print(f"ID: {s['ID']}, Name: {s['Name']}, Age: {s['Age']}, Course: {s['Course']}")

# -------------------------------
# Search student
# -------------------------------
def search_student(students):
    print("\n--- Search Student ---")
    search_id = input("Enter Student ID: ")
    for s in students:
        if s["ID"] == search_id:
            print(f"Found: {s}")
            return
    print("❌ Student not found.")

# -------------------------------
# Delete student
# -------------------------------
def delete_student(students):
    print("\n--- Delete Student ---")
    delete_id = input("Enter Student ID: ")
    for s in students:
        if s["ID"] == delete_id:
            students.remove(s)
            save_students(students)
            print("🗑 Student deleted successfully!")
            return
    print("❌ Student not found.")

# -------------------------------
#  Update student
# -------------------------------    
def update_student(students):
    print("\n--- Update Student ---")
    update_id = input("Enter Student ID to update: ")

    for s in students:
        if s["ID"] == update_id:
            print("Leave blank to keep old value")

            new_name = input(f"Enter new name ({s['Name']}): ")
            new_age = input(f"Enter new age ({s['Age']}): ")
            new_course = input(f"Enter new course ({s['Course']}): ")

            if new_name:
                s["Name"] = new_name
            if new_age:
                s["Age"] = new_age
            if new_course:
                s["Course"] = new_course

            save_students(students)
            print("✅ Student updated successfully!")
            return

    print("❌ Student not found.")

# -------------------------------
# Main Menu
# -------------------------------
def main():
    students = load_students()

    while True:
        print("\n===== 🎓 STUDENT MANAGEMENT SYSTEM 🎓 =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Update Student")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            add_student(students)
        elif choice == '2':
            view_students(students)
        elif choice == '3':
            search_student(students)
        elif choice == '4':
            delete_student(students)
        elif choice == '5':
            update_student(students)
        elif choice == '6':
            print("👋 Exiting program...")
            break
        else:
            print("❌ Invalid choice!")

# Run program
main()