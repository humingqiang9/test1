class BankAccount:
    def __init__(self, initial_balance=0):
        """Initialize the bank account with an optional initial balance."""
        self.balance = initial_balance
    
    def deposit(self, amount):
        """Deposit money into the account."""
        if amount > 0:
            self.balance += amount
            return f"Deposited ${amount}. New balance: ${self.balance}"
        else:
            return "Deposit amount must be positive."
    
    def withdraw(self, amount):
        """Withdraw money from the account."""
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                return f"Withdrew ${amount}. New balance: ${self.balance}"
            else:
                return "Insufficient funds."
        else:
            return "Withdrawal amount must be positive."
    
    def get_balance(self):
        """Return the current balance."""
        return self.balance

# Example usage:
if __name__ == "__main__":
    account = BankAccount(100)  # Create an account with $100 initial balance
    print(f"Initial balance: ${account.get_balance()}")
    
    print(account.deposit(50))   # Deposit $50
    print(account.withdraw(30))  # Withdraw $30
    print(account.withdraw(200)) # Try to withdraw $200 (should fail)
    print(f"Final balance: ${account.get_balance()}")