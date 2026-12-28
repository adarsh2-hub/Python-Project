class BankAccount:
    def __init__(self,acc_holder_name,balance):
        self.acc_holder_name=acc_holder_name
        self.__balance=balance
    def check_balance(self):
        print("Current Balance:",self.__balance)
    def deposit(self,amount):
        self.amount=amount
        self.__balance+=amount
        print(f"Deposit Amount:{self.amount} and New Balance:{self.__balance}")
    def withdraw(self,amount):
        if self.__balance>amount:
            self.amount=amount
            self.__balance-=amount
            print(f"Withdraw Balance:{self.amount} and Current Balance:{self.__balance}")
        else:
            print("Insufficient Balance.")
banckaccount=BankAccount("Adarsh",22220)
banckaccount.check_balance()
banckaccount.deposit(2)
banckaccount.withdraw(20)