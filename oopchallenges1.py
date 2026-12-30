class Account:
    def create_account(self):
        print("Account is created successfully..")
    def check_balance(self,balance):
        self._balance=balance
        print(f"check balance:{self._balance}")
    def deposit(self,amount):
        self._balance+=amount
        print(f"deposite amount is:{amount} after the account balance is:{self._balance}")
    def withdraw(self,amount):
        if self._balance>amount:
            self._balance-=amount
            print(f"withraw the amount is:{amount} after the balance:{self._balance}")
        else:
            print("Insufficient Balance..")
class Saving_Account(Account):
    def calculate_interest(self,interest=4):
        self.interest=interest
        interest_cal=self._balance*interest
        print(f"interest is{interest_cal}")
        return interest_cal

account=Account()
account.create_account()
account.check_balance(1000)
account.deposit(200)
account.withdraw(100)