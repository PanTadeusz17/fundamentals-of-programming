class BankAccount:
    def __init__(self, account_no):
        self.account_no = account_no
        self.balance = 0.0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds on the account")
        else:
            self.balance -= amount

    def display(self):
        formatted_balance = f"{self.balance:.2f}".replace(".", ",")
        print(f"Bank Account No: {self.account_no}")
        print(f"Balance: PLN {formatted_balance}\n")


def main():
    account = BankAccount("12 3456 5555 9090 1111 0000 7722")
    account.display()
    account.deposit(25.30)
    account.display()
    account.withdraw(31.70)
    account.display()
    account.withdraw(14)
    account.display()


if __name__ == "__main__":
    main()
