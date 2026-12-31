def menu():
    print("---FOOD***TYPES---")
    print("1.Biriyani\n2.Noodles\n3.Chiken-Sukka\n4.Veg-Biriyani\n")
while True:
    menu()
    choice=input("Enter Your Choice:")
    if choice=='1':
        print("Customer is choose the option 1.")
    elif choice=='2':
        print("Customer is choose the option 2.")
    elif choice=='3':
        print("Customer is choose the option 3.")
    elif choice=='4':
        print("Customer is choose the option 4.")
    else:
        print("Cutomer is go back from the hotel.")
        break