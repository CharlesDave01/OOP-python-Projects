class Snack:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    
class Snackbar:
    def __init__(self):
        self.snack = [
            Snack("burger", 50),
            Snack("Fries", 30),
            Snack("coke", 15),
        ]
        self.balance = 0
        self.orders = [] 
    
    def show_menu(self):
        print("----Welcome to SnakBar----")
        for i, snack in enumerate(self.snack, 1):
            print(f"{i}. {snack.name} - {snack.price}")
        print(f"\nCurrent Balance: {self.balance} PHP")
    @property
    def add_money(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Your balance: {self.balance}")
        else:
            print("Invalid Input")
    
    def buy_snack(self, choice):
        if 1 <= choice <= len(self.snack):
            snack = self.snack[choice - 1]
            if self.balance >= snack.price:
                self.balance -= snack.price
                self.orders.append(snack.name)
                print(f"You bought {snack.name}! Remaining balance: {self.balance} PHP")
            else:
                print(f"Insufficient balance for {snack.name}. It costs {snack.price} PHP.")
        else:
            print("Invalid choice! Please choose a valid snack number.")
    
    def show_balance(self):
        print(f"Your current balance is: {self.balance} PHP")
    
    def show_orders(self):
        if self.orders:
            print("\nYour orders:")
            for i, order in enumerate(self.orders, 1):
                print(f"{i}. {order}")
        else:
            print("You have no orders yet.")
        


def main():
    machine = Snackbar()

    while True:
        print("\n--- Snack Bar Menu ---")
        print("1. Show Menu")
        print("2. Add Money")
        print("3. Buy Snack")
        print("4. Show Balance")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            machine.show_menu()
        elif choice == "2":
            amount = int(input("Enter amount to add: "))
            machine.add_money(amount)
        elif choice == "3":
            machine.show_menu()
            choice = int(input("Enter snack number: "))
            machine.buy_snack(choice)
        elif choice == "4":
            machine.show_balance()
        elif choice == "5":
            machine.show_orders()
        elif choice == "6":
            print("Thank you for visiting the Snack Bar!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
        


        