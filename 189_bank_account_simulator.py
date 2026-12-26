"""
Project 189: Bank Account OOP Simulator
Concepts: Object-Oriented Programming (encapsulation, methods, attributes).
"""
class BankAccount:
    def __init__(self, owner, initial_balance=0.0):
        self.owner = owner
        self.balance = initial_balance
        self.transactions = [f"Account opened with balance: ${initial_balance:.2f}"]

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposit: +${amount:.2f}")
            print(f"Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("[X] Insufficient funds.")
        elif amount > 0:
            self.balance -= amount
            self.transactions.append(f"Withdrawal: -${amount:.2f}")
            print(f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")

    def statement(self):
        print(f"\n=== STATEMENT FOR {self.owner.upper()} ===")
        for t in self.transactions:
            print(f" • {t}")
        print(f"Current Balance: ${self.balance:.2f}\n")

def main():
    acc = BankAccount("Sarah Connor", 500.0)
    acc.deposit(150.0)
    acc.withdraw(70.0)
    acc.statement()

if __name__ == "__main__":
    main()
