import json
import os
from student import Student


class StudentManager:

    def __init__(self):
        self.file_name = "students.json"
        self.students = []
        self.load_students()

    def load_students(self):

        if os.path.exists(self.file_name):

            try:
                with open(self.file_name, "r") as file:

                    data = json.load(file)

                    for student in data:

                        self.students.append(
                            Student(
                                student["student_id"],
                                student["name"],
                                student["age"]
                            )
                        )

            except:
                self.students = []

    def save_students(self):

        data = []

        for student in self.students:
            data.append(student.to_dict())

        with open(self.file_name, "w") as file:
            json.dump(data, file, indent=4)

    def add_student(self):

        try:
            student_id = int(input("Enter Student ID: "))

            for student in self.students:
                if student.student_id == student_id:
                    print("Student ID already exists.")
                    return

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))

            student = Student(student_id, name, age)

            self.students.append(student)

            self.save_students()

            print("Student added successfully.")

        except ValueError:
            print("Invalid input.")

    def view_students(self):

        if not self.students:
            print("No students found.")
            return

        print("\n----- STUDENT RECORDS -----")

        for student in self.students:

            print(
                f"ID: {student.student_id}, "
                f"Name: {student.name}, "
                f"Age: {student.age}"
            )

    def search_student(self):

        try:
            student_id = int(input("Enter Student ID to search: "))

            for student in self.students:

                if student.student_id == student_id:

                    print("\nStudent Found")

                    print(
                        f"ID: {student.student_id}, "
                        f"Name: {student.name}, "
                        f"Age: {student.age}"
                    )

                    return

            print("Student not found.")

        except ValueError:
            print("Invalid ID.")

    def update_student(self):

        try:
            student_id = int(input("Enter Student ID to update: "))

            for student in self.students:

                if student.student_id == student_id:

                    student.name = input("Enter New Name: ")
                    student.age = int(input("Enter New Age: "))

                    self.save_students()

                    print("Student updated successfully.")

                    return

            print("Student not found.")

        except ValueError:
            print("Invalid input.")

    def delete_student(self):

        try:
            student_id = int(input("Enter Student ID to delete: "))

            for student in self.students:

                if student.student_id == student_id:

                    self.students.remove(student)

                    self.save_students()

                    print("Student deleted successfully.")

                    return

            print("Student not found.")

        except ValueError:
            print("Invalid ID.")