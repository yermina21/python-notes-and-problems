class Employee:
    def __init__(self, name, positions, salary):
        if not name:
            raise ValueError("empty names")
        if not positions:
            raise ValueError("empty positions")
        if salary < 0:
            raise ValueError("salaries less than 0")
        self.name = name
        self.positions = positions
        self.salary = salary

    def give_raise(self, amount):
        self.salary += amount
     
        
    def __str__(self):
        return(
            f"Name: {self.name}\n"
            f"Position: {self.positions}\n"
            f"Salary: ${self.salary:.2f}"
        )
    


def main():
    try:
        name = input("name: ")
        positions = input("positions: ")
        salary = int(input("salary: "))

        e = Employee (name ,positions, salary)

        while True:
            try:
                print("\n1. Give Raise")
                print("2. Show Employee")
                print("3. Exit")

                choose = input("choose: ")
                if choose == "1":
                    amount = float(input("Raise Amount: "))
                    e.give_raise(amount)
                    print("Raise applied successfully")

                elif choose == "2":
                    print(e)
                elif choose == "3":
                    break
                else:
                    print("invalid choice")
            except ValueError as e:
                print(e)
    except ValueError as e:
        print(e)
            

if __name__ == "__main__":
    main()