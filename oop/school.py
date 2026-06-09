class Person:
    def __init__(self,name):
        if not name:
            raise ValueError("empty names")
        self.name = name

class Student(Person):
    def __init__(self, name, grade):
        super().__init__(name)
        if not grade:
            raise ValueError("empty names")
        self.grade = grade

    def introduce(self):
        return f"Hi, I'm {self.name} and I'm in grade {self.grade}."

    def __str__(self):
        return f"Student: {self.name}, Grade: {self.grade}"

class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        if not subject:
            raise ValueError("empty names")
        self.subject = subject
    def introduce(self):
        return f"Hi, I'm {self.name} and I teach {self.subject}."
    def __str__(self):
        return f"Teacher: {self.name}, Subject: {self.subject}"


def main():
    try:
        stu_name = input("Student Name: ")
        grade = input("Grade: ")
        tea_name = input("\nTeacher Name: ")
        subject = input("Subject:")
        stu = Student(stu_name,grade)
        tea = Teacher(tea_name, subject)
        print(stu)
        print(stu.introduce())
        print(tea)
        print(tea.introduce())

    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()