class destination:
    def __init__(self, name, fare):
        self.name = name
        self.fare = fare

class BusFareMachine:
    def __init__(self):
        self.destination = [
            destination("Tagaytay", 20),
            destination("Indang", 30),
            destination("Dasmarinias", 40),
        ]

        self.balance = 0

    def show_menu(self):
        print("\n---- BUS FARE ----")
        for i, d in enumerate(self.destination, 1):
            print(f"{i}. {d.name} - {d.fare} PHP")
        print(f"\n Current Balance: {self.balance} PHP")

    def insert_money(self, amount):
        if amount > 0:
            self.balance += amount
            print(f" You inserted {amount} PHP. Current balance: {self.balance} PHP")
        else:
            print(" Invalid amount.")

    def buy_ticket(self, choice):
        if 1 <= choice <= len(self.destination):
            dest = self.destination[choice - 1]   
            if self.balance >= dest.fare:         
                self.balance -= dest.fare
                print(f" Ticket issued for {dest.name}! Fare: {dest.fare} PHP")
                print(f"Remaining balance: {self.balance} PHP")
            else:
                print(f" Not enough money for {dest.name}. Fare: {dest.fare} PHP")
        else:
            print(" Invalid destination.")
    
    def return_change(self):
        if self.balance > 0:
            print(f" Returning change: {self.balance} PHP")
        else:
            print("No more change")


machine = BusFareMachine()


while True:
    machine.show_menu()
    print("\nOptions:")
    print("1. Insert Money")
    print("2. Buy Ticket")
    print("3. Return Change & Exit")

    choice = input("Choose Option: ")

    if choice == "1":
        try:
            amount = int(input("Enter amount to pay: "))
            machine.insert_money(amount)
        except ValueError:
            print("Invalid Input: ")
    
    elif choice == "2":
        try:
            destination = int(input("Enter destination number: "))
            machine.buy_ticket(destination)
        except ValueError:
            print(" Please enter a valid number.")
    elif choice == "3":
        machine.return_change()
        print(" Thank you for riding with us!")
        break
    else:
        print(" Invalid option. Try again.")