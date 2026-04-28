import json
import os

file_name = "students.json"

# Create file if not exists
if not os.path.exists(file_name):
    with open(file_name, "w") as f:
        json.dump([], f)


def load_data():
    with open(file_name, "r") as f:
        return json.load(f)


def save_data(data):
    with open(file_name, "w") as f:
        json.dump(data, f, indent=4)


while True:
    print("\nStudent Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        data = load_data()

        sid = input("Enter ID: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        course = input("Enter Course: ")

        student = {
            "id": sid,
            "name": name,
            "age": age,
            "course": course
        }

        data.append(student)
        save_data(data)
        print("Student Added Successfully")

    elif choice == "2":
        data = load_data()

        print("\nStudent Records")
        for student in data:
            print(student)

    elif choice == "3":
        data = load_data()

        sid = input("Enter Student ID to update: ")

        for student in data:
            if student["id"] == sid:
                student["name"] = input("Enter New Name: ")
                student["age"] = input("Enter New Age: ")
                student["course"] = input("Enter New Course: ")
                save_data(data)
                print("Student Updated")
                break
        else:
            print("Student Not Found")

    elif choice == "4":
        data = load_data()

        sid = input("Enter Student ID to delete: ")

        new_data = []

        for student in data:
            if student["id"] != sid:
                new_data.append(student)

        save_data(new_data)
        print("Student Deleted")

    elif choice == "5":
        print("Thank You")
        break

    else:
        print("Invalid Choice")
        


