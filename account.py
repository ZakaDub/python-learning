class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance
   
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Error, amount of money can not be 0 or less.")
    
    def withdraw(self, amount):
        if amount <= 0:
            print("Number is incorrect.")
        elif self.__balance - amount < 0:
            print("Not enough money.")
        else:
            self.__balance -= amount
    
    def get_balance(self):
        return self.__balance

class SavingsAccount(Account):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
    
    def add_interest(self):
        self.deposit(self.get_balance() / 100 * self.interest_rate)
    


class CreditAccount(Account):
    def __init__(self, owner, balance, credit_limit):
            super().__init__(owner, balance)
            self.credit_limit = credit_limit
    
    def withdraw(self, amount):
        if amount <= 0:
            print("Number is incorrect.")
        elif self.get_balance() - amount < -self.credit_limit:
            print("Error, limit reached.")
        else:
            self._Account__balance -= amount
