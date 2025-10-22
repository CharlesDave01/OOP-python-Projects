from venmachine import VendingMachine

def main():
    machine = VendingMachine() 

    while True:
        print("===== WELCOME TO VendingMachine =====")
        print("1. Show Menu")
        print("2. Add Money")
        print("3. Buy Snack")
        print("4. Show Orders")
        print("5. Exit")

        choice = input("Enter Your Choice: ") 

        if choice == "1":
            machine.show_menu()
        elif choice == "2":
            try:
                amount = int(input("Enter amount: "))
                machine.insert_money(amount)
            except:
                print("Invalid Input. Please Enter Amount: ")
        elif choice == "3":
            try:
                choice = int(input("Enter Order: "))
                machine.buy_product(choice)
            except:
                print("Invalid Input. Please Enter Order: ")
        elif choice == "4":
            machine.show_order()
        elif choice == "5":
            print("Thank you for Ordering")
            break
        else: 
            print("Invalid Input")

if __name__ == "__main__":
    main()
        