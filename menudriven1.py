def menu():
    print("--MENU DRIVEN--")
    print("1.Option 1")
    print("2.Option 2")
    print("3.Option 3")
    print("4.Exit")
while True:
    menu()
    choice=int(input("Enter Your Choice:"))
    if choice=='1':
        print("You Selected Option 1.")
    elif choice=='2':
        print("You Selected Option 2.")
    elif choice=='3':
        print("You Selected Option 3.")
    elif choice=='4':
        print("Exiting the program..GoodBye!..")
        break
    else:
        print("Invalid Choice..Try Again!")
        break