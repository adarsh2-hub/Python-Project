balance=10000
while True:
    print("--Bank System--")
    print("1.Check Balance")
    print("2.Deposit Money")
    print("3.Withdraw Money")
    print("Exit")
    choice=int(input("Enter Your Choice:"))
    if choice=='1':
         print("check balance is:",balance)
    elif choice=='2':
        amount=int(input("Enter the amount:"))
        if amount>0:
            balance+=amount
            print(f"balance is:{balance}")
    elif choice=='3':
        amount=int(input("enter the number:"))
        if amount<=balance:
            balance-=amount
            print(f"remaining amount is:{balance}")
        else:
            print("Insufficient Balance!..")
    elif choice=='4':
        print("Thank you for using this banking system..")
        break
    else:
        print("Invalid Choice! Try again later..")
        break