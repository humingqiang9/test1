import random
import string

class BankAccount:
    def __init__(self, account_holder, initial_balance=0):
        self.account_holder = account_holder
        self.balance = initial_balance
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"Deposited ${amount}. New balance: ${self.balance}"
        else:
            return "Deposit amount must be positive"
    
    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                return f"Withdrew ${amount}. New balance: ${self.balance}"
            else:
                return "Insufficient funds"
        else:
            return "Withdrawal amount must be positive"
    
    def get_balance(self):
        return f"Current balance: ${self.balance}"
    
    def __str__(self):
        return f"Account holder: {self.account_holder}, Balance: ${self.balance}"

# Example usage
if __name__ == "__main__":
    # Create a new account
    account = BankAccount("John Doe", 100)
    print(account)
    
    # Deposit money
    print(account.deposit(50))
    
    # Withdraw money
    print(account.withdraw(30))
    
    # Check balance
    print(account.get_balance())
    
    # Try to withdraw more than balance
    print(account.withdraw(200))