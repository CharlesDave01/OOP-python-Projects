class burger:
    def __init__(self, name, price):
        self.price = price
        self.name = name

class burgeran:
    def __init__(self):
        self.burger = [
            burger("Cheesy Burger", 50),
            burger("beef Burger", 40),
            burger("Cheesy Hotgog", 55),
        ]
        self.balance = 0
        self.orders = []
    
    def show_menu(self):
        print("===== WELCOME TO BURGERAN =====")
        for i, burger in enumerate(self.burger, 1):
            print(f"{i}. {burger.name} - {burger.price}")
        print(f"Your current Balance: {self.balance}")
    
    def add_money(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Your current balance: {self.balance} PHP")
        else: 
            print("Invalid Input")

    def buy_burger(self, choice):
        if 1 <= choice <= len(self.burger):
            burger = self.burger[choice - 1]
            if self.balance >= burger.price:
                self.balance -= burger.price
                self.orders.append(burger.name)
                print(f"Your current balance: {self.balance}")
                print(f"Your bought: {burger.name}")
            else:
                print(f"Insufficient balance for {burger.name}. It costs {burger.price} PHP.")
        else:
            print("Invalid Input")
    
    def show_orders(self):
        if self.orders:
            print("\nYour orders:")
            for i, orders in enumerate(self.orders, 1):
                print(f"{i}. {orders}")
        else:
            print("Your did not order yes bitch")

def main():
    machine = burgeran()

    while True:
        print("===== WELCOME TO BURGERAN =====")
        print("1. Show Menu")
        print("2. Add Money")
        print("3. Buy Snack")
        print("4. Show Balance")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            machine.show_menu()
        elif choice == "2":
            amount = int(input("ENTER AMOUNT: "))
            machine.add_money(amount)
        elif choice == "3":
            choice = int(input("ENTER YOUR ORDER: "))
            machine.buy_burger(choice)
        elif choice == "4":
            machine.show_orders()
        elif choice == "5":
            print("Thank you for eating with us")
            break
        else:
            print("Invalid")

if __name__ == "__main__":
    main()
 

