students = []

def add_student():
    print("\n--- Add Student ---")
    student_id = int(input("Enter ID: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)
    print("Student added successfully!")

def view_students():
    print("\n--- Student List ---")
    if len(students) == 0:
        print("No records found.")
    else:
        for s in students:
            print(f"ID: {s['id']} | Name: {s['name']} | Age: {s['age']} | Course: {s['course']}")

def update_student():
    print("\n--- Update Student ---")
    student_id = int(input("Enter ID to update: "))

    for s in students:
        if s["id"] == student_id:
            s["name"] = input("Enter new name: ")
            s["age"] = int(input("Enter new age: "))
            s["course"] = input("Enter new course: ")
            print("Record updated!")
            return

    print("Student not found!")

def delete_student():
    print("\n--- Delete Student ---")
    student_id = int(input("Enter ID to delete: "))

    for s in students:
        if s["id"] == student_id:
            students.remove(s)
            print("Record deleted!")
            return

    print("Student not found!")

def menu():
    while True:
        print("\n--- Student Management System (Advanced) ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

menu()
