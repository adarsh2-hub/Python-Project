class BankAccount:
    def __init__(self,balance,account_number):
        self.__account_number=account_number
        self.__balance=balance
    def check_balance(self):
        print(f"Current Balance is:{self.__balance}")
    def deposit(self,amount):
        self.__balance+=amount
        print(f"Deposited Amount is:{amount}")
    def withdraw(self,amount):
        if amount<=self.__balance:
            self.__balance-=amount
            print(f"Withdraw the amount is:{amount}")
        else:
            print("Insufficient Balance")
b_a=BankAccount(123456,4000)
b_a.check_balance()
b_a.deposit(3000)
b_a.withdraw(1000)
b_a.check_balance()