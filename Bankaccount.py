
class BankAccount:
    def __init__(self, account_number, holder_name, balance=0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.account_number = account_number
        self.holder_name = holder_name
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")

        self.__balance += amount
        self.save_transaction("Deposited", amount)
        print("Amount deposited successfully!")

    def withdrawal(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")

        if self.__balance - amount < 0:
            raise ValueError("Insufficient balance")

        self.__balance -= amount
        self.save_transaction("Withdrawn", amount)
        print("Withdrawal successful!")

    def save_transaction(self, transaction, amount):
        with open("transaction_history.txt", "a") as file:
            file.write(
                f"{self.account_number} | "
                f"{self.holder_name} | "
                f"{transaction} | "
                f"{amount} | "
                f"Balance: {self.__balance}\n"
            )

    def balance_enquiry(self):
        print("Account Number:", self.account_number)
        print("Account Holder:", self.holder_name)
        print("Balance:", self.__balance)


class SavingsAccount(BankAccount):
    def __init__(self, account_number, holder_name, balance=1000,
                 minimum_balance=1000):
        if balance < minimum_balance:
            raise ValueError("Initial balance below minimum balance")

        super().__init__(account_number, holder_name, balance)
        self.minimum_balance = minimum_balance

    def withdrawal(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")

        if self.get_balance() - amount < self.minimum_balance:
            raise ValueError("Minimum balance must be maintained")

        super().withdrawal(amount)


class CurrentAccount(BankAccount):
    def __init__(self, account_number, holder_name, balance=0,
                 overdraft_limit=5000):
        if overdraft_limit < 0:
            raise ValueError("Overdraft limit cannot be negative")

        super().__init__(account_number, holder_name, balance)
        self.overdraft_limit = overdraft_limit

    def withdrawal(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")

        if self.get_balance() - amount < -self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded")

        # Parent method checks against zero balance.
        # Current account permits an approved overdraft.
        self._BankAccount__balance = (
            self.get_balance() - amount
        )
        self.save_transaction("Withdrawn", amount)
        print("Withdrawal successful!")


# Main program
try:
    savings = SavingsAccount(1001, "Nagendra", 10000)
    current = CurrentAccount(1002, "Rahul", 2000, 5000)

    savings.deposit(2000)
    savings.withdrawal(3000)
    savings.balance_enquiry()

    print("--------------------")

    current.deposit(1000)
    current.withdrawal(5000)
    current.balance_enquiry()

except ValueError as error:
    print("Bank error:", error)
