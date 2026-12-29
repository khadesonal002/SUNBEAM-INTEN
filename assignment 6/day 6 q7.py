class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        self.balance = self.balance - amount
        print("Withdrawn:", amount)

    def display(self):
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)


b1 = BankAccount(12345, 5000)
b1.deposit(1000)
b1.withdraw(500)
b1.display()