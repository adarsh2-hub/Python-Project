class BankAccount:
    def __init__(self,balance):
        self.__balance=balance
    def get_balance(self):
        return self.__balance
    def set_balance(self,amount):
        if amount>=0:
            self.__balance=amount
            print("Balance Update Successfully.")
        else:
            print("Error: Invalid Balance")
bankaccount=BankAccount(10000)
print("Current Balance:",bankaccount.get_balance())
bankaccount.set_balance(50000)
print(f"Updated Balance:{bankaccount.get_balance()}")
bankaccount.set_balance(-1000)