# Concept: class, object, attributes, and methods.


class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def introduce(self):
        print(f"Hi, my name is {self.name}.")
        print(f"I am {self.age} years old and study in {self.grade}.")

    def study(self, subject):
        print(f"{self.name} is studying {subject}.")


def main():
    print("Example 1: Class and Object")
    print("-" * 30)

    student_1 = Student("Asha", 14, "9th grade")
    student_2 = Student("Rahul", 15, "10th grade")

    print("First object:")
    print(f"Name: {student_1.name}")
    print(f"Grade: {student_1.grade}")
    student_1.introduce()
    student_1.study("Python")

    print()
    print("Second object:")
    print(f"Name: {student_2.name}")
    print(f"Grade: {student_2.grade}")
    student_2.introduce()
    student_2.study("Mathematics")


if __name__ == "__main__":
    main()
