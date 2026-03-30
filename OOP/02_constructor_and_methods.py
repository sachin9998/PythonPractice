# Concept: constructor, object state, and instance methods.


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than 0.")
            return

        self.balance += amount
        print(f"{amount} deposited into {self.owner}'s account.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than 0.")
            return

        if amount > self.balance:
            print("Not enough balance.")
            return

        self.balance -= amount
        print(f"{amount} withdrawn from {self.owner}'s account.")

    def show_balance(self):
        print(f"Current balance for {self.owner}: {self.balance}")


def main():
    print("Example 2: Constructor and Methods")
    print("-" * 35)

    account = BankAccount("Neha", 1000)
    account.show_balance()

    account.deposit(500)
    account.show_balance()

    account.withdraw(300)
    account.show_balance()

    account.withdraw(2000)


if __name__ == "__main__":
    main()
