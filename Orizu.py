class Account:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.balance


# Child class
class DigitalWallet(Account):
    def __init__(self, balance=0, wallet_id=""):
        super().__init__(balance)
        self.wallet_id = wallet_id

    def send_money(self, amount):
        self.withdraw(amount)
        print(f"Sent {amount} from wallet {self.wallet_id}")


# New subclass (SavingsAccount)
class SavingsAccount(Account):
    def __init__(self, balance=0, interest=0):
        super().__init__(balance)
        self._interest = interest   # protected attribute

    def set_interest(self, rate):
        self._interest = rate

    def get_interest(self):
        return self._interest

    def get_balance(self):
        # You can modify this to include interest
        return self.__balance + (self.balance * self._interest / 100)


# Testing the classes
acc = Account(1000)
acc.deposit(500)
print("Account Balance:", acc.get_balance())

wallet = DigitalWallet(2000, "DW123")
wallet.send_money(300)
print("Wallet Balance:", wallet.get_balance())

savings = SavingsAccount(1000, 5)
print("Savings Balance with Interest:", savings.get_balance())
