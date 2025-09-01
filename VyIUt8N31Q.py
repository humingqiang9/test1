class BankAccount:
    """A simple bank account class with deposit and withdraw methods."""
    
    def __init__(self, initial_balance=0):
        """Initialize the bank account with an optional initial balance."""
        self.balance = initial_balance
    
    def deposit(self, amount):
        """Deposit money into the account.
        
        Args:
            amount (float): The amount to deposit.
            
        Returns:
            float: The new balance.
            
        Raises:
            ValueError: If the deposit amount is negative.
        """
        if amount < 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance
    
    def withdraw(self, amount):
        """Withdraw money from the account.
        
        Args:
            amount (float): The amount to withdraw.
            
        Returns:
            float: The new balance.
            
        Raises:
            ValueError: If the withdrawal amount is negative or exceeds the balance.
        """
        if amount < 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        return self.balance
    
    def get_balance(self):
        """Get the current account balance.
        
        Returns:
            float: The current balance.
        """
        return self.balance

# Example usage:
if __name__ == "__main__":
    # Create a new account with initial balance of $100
    account = BankAccount(100)
    
    # Deposit $50
    account.deposit(50)
    print(f"Balance after deposit: ${account.get_balance()}")
    
    # Withdraw $30
    account.withdraw(30)
    print(f"Balance after withdrawal: ${account.get_balance()}")