class Employee:

    def __init__(self, name, position, salary):

        if not name:
            raise ValueError("Invalid name")

        if not position:
            raise ValueError("Invalid position")

        if salary < 0:
            raise ValueError("Invalid salary")

        self.name = name
        self.position = position
        self.salary = salary

    def give_raise(self, amount):

        if amount <= 0:
            raise ValueError("Invalid raise amount")

        self.salary += amount

    def __str__(self):

        return (
            f"Name: {self.name}\n"
            f"Position: {self.position}\n"
            f"Salary: ${self.salary:.2f}"
        )


def main():

    try:
        name = input("Name: ")
        position = input("Position: ")
        salary = float(input("Salary: "))

        employee = Employee(name, position, salary)

        while True:

            print("\n1. Give Raise")
            print("2. Show Employee")
            print("3. Exit")

            choice = input("Choose: ")

            try:

                if choice == "1":

                    amount = float(input("Raise Amount: "))
                    employee.give_raise(amount)

                    print("Raise applied successfully")

                elif choice == "2":

                    print(employee)

                elif choice == "3":

                    break

                else:

                    print("Invalid choice")

            except ValueError as e:
                print(e)

    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()