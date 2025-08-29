import random
import string

class BankAccount:
    def __init__(self, account_holder, initial_balance=0):
        self.account_holder = account_holder
        self.balance = initial_balance
        self.account_number = self._generate_account_number()
    
    def _generate_account_number(self):
        """Generate a random account number."""
        return ''.join(random.choices(string.digits, k=10))
    
    def deposit(self, amount):
        """Deposit money into the account."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance
    
    def withdraw(self, amount):
        """Withdraw money from the account."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        return self.balance
    
    def get_balance(self):
        """Return the current balance."""
        return self.balance
    
    def __str__(self):
        return f"Account({self.account_holder}, {self.account_number}, Balance: ${self.balance:.2f})"

# Example usage
if __name__ == "__main__":
    # Create a new account
    account = BankAccount("John Doe", 100.0)
    print(account)
    
    # Deposit money
    account.deposit(50)
    print(f"Balance after deposit: ${account.get_balance():.2f}")
    
    # Withdraw money
    account.withdraw(30)
    print(f"Balance after withdrawal: ${account.get_balance():.2f}")