class BankAccount:

    def __init__(self, owner, balance):
        if not owner:
            raise ValueError("Owner name cannot be empty")

        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount < 0:
            raise ValueError("Deposit amount cannot be negative")

        self.balance += amount

    def withdraw(self, amount):
        if amount < 0:
            raise ValueError("Withdrawal amount cannot be negative")

        if amount > self.balance:
            raise ValueError("Insufficient funds")

        self.balance -= amount

    def __str__(self):
        return f"Owner: {self.owner}, Balance: ${self.balance:.2f}"


def main():
    try:
        owner = input("Name: ")
        balance = float(input("Initial Balance: "))

        account = BankAccount(owner, balance)

        while True:
            print("\n1. Deposit")
            print("2. Withdraw")
            print("3. Show Account")
            print("4. Exit")

            choice = input("Choose: ")

            try:
                if choice == "1":
                    amount = float(input("Amount: "))
                    account.deposit(amount)
                    print("Deposited successfully")

                elif choice == "2":
                    amount = float(input("Amount: "))
                    account.withdraw(amount)
                    print("Withdrawal successful")

                elif choice == "3":
                    print(account)

                elif choice == "4":
                    break

                else:
                    print("Invalid choice")

            except ValueError as e:
                print(e)

    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()