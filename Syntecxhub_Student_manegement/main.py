import json
import os


# Student Class
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade


# Student Manager Class
class StudentManager:
    def __init__(self):
        self.students = []
        self.load_students()

    # Load students from JSON file
    def load_students(self):
        if os.path.exists("students.json"):
            with open("students.json", "r") as file:
                self.students = json.load(file)

    # Save students to JSON file
    def save_students(self):
        with open("students.json", "w") as file:
            json.dump(self.students, file, indent=4)

    # Add Student
    def add_student(self):
        student_id = input("Enter Student ID: ")

        # Check unique ID
        for student in self.students:
            if student["ID"] == student_id:
                print("Error: Student ID already exists!")
                return

        name = input("Enter Student Name: ")
        grade = input("Enter Student Grade: ")

        student = {
            "ID": student_id,
            "Name": name,
            "Grade": grade
        }

        self.students.append(student)
        self.save_students()

        print("Student Added Successfully!")

    # View Students
    def view_students(self):
        if not self.students:
            print("No Student Records Found.")
            return

        print("\n===== Student Records =====")

        for student in self.students:
            print(
                f"ID: {student['ID']} | "
                f"Name: {student['Name']} | "
                f"Grade: {student['Grade']}"
            )

    # Update Student
    def update_student(self):
        student_id = input("Enter Student ID to Update: ")

        for student in self.students:
            if student["ID"] == student_id:

                print("\nCurrent Details")
                print(f"Name : {student['Name']}")
                print(f"Grade: {student['Grade']}")

                student["Name"] = input("Enter New Name: ")
                student["Grade"] = input("Enter New Grade: ")

                self.save_students()

                print("Student Updated Successfully!")
                return

        print("Student Not Found!")

    # Delete Student
    def delete_student(self):
        student_id = input("Enter Student ID to Delete: ")

        for student in self.students:
            if student["ID"] == student_id:
                self.students.remove(student)

                self.save_students()

                print("Student Deleted Successfully!")
                return

        print("Student Not Found!")


# Main Program
manager = StudentManager()

while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        manager.add_student()

    elif choice == "2":
        manager.view_students()

    elif choice == "3":
        manager.update_student()

    elif choice == "4":
        manager.delete_student()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please Try Again.")