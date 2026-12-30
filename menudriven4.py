def menu():
    print("1.create account\n2.check balance\n3.deposit balance\n4.withdraw balance")
choice=int(input("Enter Your Choice:"))
if choice=='1':
    print("Account is created successfully..")
elif choice=='2':
    def check_balance(balance):
        balance=balance
        print(f"check balance:{balance}")
elif choice=='3':
    def deposit(amount):
        balance+=amount
        print(f"deposite amount is:{amount} after the account balance is:{balance}")
elif choice=='4':
    def withdraw(amount):
        if balance>amount:
            balance-=amount
            print(f"withraw the amount is:{amount} after the balance:{balance}")
        else:
            print("Insufficient Balance..")
else:
    print("Exit Successfully!..")