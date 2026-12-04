class Student:
    def __init__(self, roll_no, name, age):
        self.roll_no = roll_no
        self.name = name
        self.age = age

    def display(self):
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Age:", self.age)
        print("--------------------")


class StudentManagementSystem:
    def __init__(self):
        self.studentsList = []

    def add_student(self, roll_no, name, age):
        student = Student(roll_no, name, age)
        self.studentsList.append(student)

    def display_students(self):
        if not self.studentsList:
            print("No student records found.")
            return

        for student in self.studentsList:
            student.display()


def main():
    system = StudentManagementSystem()

    system.add_student(1, "om", 20)
    system.add_student(2, "tanmay", 20)

    system.display_students()


if __name__ == "__main__":
    main()