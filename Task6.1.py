class BankAccount:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self._balance = balance  # Protected attribute

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"Deposited {amount}. New balance: {self._balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            print(f"Withdrew {amount}. New balance: {self._balance}")
        else:
            print("Withdrawal denied: insufficient balance or invalid amount.")

    def get_balance(self):
        return self._balance


class SavingsAccount(BankAccount):
    def __init__(self, account_number, balance=0, interest_rate=0.5):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        interest = self._balance * self.interest_rate
        print(f"Interest: {interest}")
        return interest

    def deposit(self, amount):
        super().deposit(amount)

    def withdraw(self, amount):
        super().withdraw(amount)


class CurrentAccount(BankAccount):
    def __init__(self, account_number, balance=0, min_balance=500):
        super().__init__(account_number, balance)
        self.min_balance = min_balance

    def withdraw(self, amount):
        if (self._balance - amount) >= self.min_balance:
            super().withdraw(amount)
        else:
            print("Withdrawal denied: minimum balance requirement not met.")

    def deposit(self, amount):
        super().deposit(amount)

# Savings account
sa = SavingsAccount(account_number="RAJ123", balance=1000, interest_rate=0.5)
sa.deposit(500)
sa.withdraw(200)
sa.calculate_interest()

# Current account
ca = CurrentAccount(account_number="ESH456", balance=2000, min_balance=1000)
ca.deposit(300)
ca.withdraw(1500) 
ca.withdraw(500)   
