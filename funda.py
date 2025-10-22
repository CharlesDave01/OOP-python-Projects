class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class VendingMachine:
    def __init__(self):
        self.items = [
            Item("Coke", 25),
            Item("Pepsi", 30),
            Item("Water", 15),
            Item("Juice", 40),
        ]
        self.balance = 0

    def show_menu(self):
        print("\n--- Vending Machine Menu ---")
        for i, item in enumerate(self.items, 1):
            print(f"{i}. {item.name} - {item.price} PHP")
        print(f"\nCurrent Balance: {self.balance} PHP")

    def insert_money(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"You inserted {amount} PHP. Current balance: {self.balance} PHP")
        else:
            print("Invalid amount!")

    def buy_item(self, choice):
        if 1 <= choice <= len(self.items):
            item = self.items[choice - 1]
            print(f"Your order: {item.name}")
            if self.balance >= item.price:
                self.balance -= item.price
                print(f"Dispensing {item.name}... Enjoy!")
                print(f"Remaining balance: {self.balance} PHP")
            else:
                print(f"Not enough money for {item.name}. It costs {item.price} PHP.")
        else:
            print("Invalid choice!")

    def return_change(self):
        if self.balance > 0:
            print(f"Returning change: {self.balance} PHP")
            self.balance = 0
        else:
            print("No balance to return.")


# Main Program
machine = VendingMachine()

while True:
    machine.show_menu()
    print("\nOptions:")
    print("1. Insert Money")
    print("2. Buy Item")
    print("3. Return Change & Exit")

    option = input("Choose an option: ")

    if option == "1":
        try:
            amount = int(input("Enter amount to insert: "))
            machine.insert_money(amount)
        except ValueError:
            print("Please enter a valid number.")
    elif option == "2":
        try:
            choice = int(input("Enter the item number to buy: "))
            machine.buy_item(choice)
        except ValueError:
            print("Please enter a valid item number.")
    elif option == "3":
        machine.return_change()
        print("Thank you for using the vending machine!")
        break
    else:
        print("Invalid option. Try again.")
