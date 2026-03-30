# Concept: class methods, static methods, and class attributes.


class Employee:
    company = "BrightTech"
    employee_count = 0

    def __init__(self, name, email):
        self.name = name
        self.email = email
        Employee.employee_count += 1

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Company: {Employee.company}")

    @classmethod
    def from_string(cls, employee_data):
        name, email = employee_data.split(",")
        return cls(name.strip(), email.strip())

    @staticmethod
    def is_valid_email(email):
        return "@" in email and "." in email


def main():
    print("Example 6: Class Method and Static Method")
    print("-" * 43)

    employee_1 = Employee("Ishita", "ishita@brighttech.com")
    employee_2 = Employee.from_string("Arjun, arjun@brighttech.com")

    employee_1.show_details()
    print()
    employee_2.show_details()

    print()
    print(f"Total employees created: {Employee.employee_count}")
    print(
        "Is 'hello@example.com' a valid email?",
        Employee.is_valid_email("hello@example.com"),
    )
    print(
        "Is 'helloexample.com' a valid email?",
        Employee.is_valid_email("helloexample.com"),
    )


if __name__ == "__main__":
    main()
