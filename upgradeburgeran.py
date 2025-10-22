from abc import ABC, abstractmethod


class MenuItem(ABC):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @abstractmethod
    def prepare(self):
        pass



class Burger(MenuItem):
    def __init__(self, name, price, patty_type):
        super().__init__(name, price) 
        self.patty_type = patty_type


    def prepare(self):
        return f"Grilling {self.patty_type} patty for {self.name}..."


class DeluxeBurger(Burger):
    def __init__(self, name, price, patty_type, extras):
        super().__init__(name, price, patty_type)
        self.extras = extras 


    def prepare(self):
        extras_str = ", ".join(self.extras)
        return f"Preparing {self.name} with {self.patty_type} patty + extras ({extras_str})"



class Burgeran:
    def __init__(self):
        self.menu = [
            Burger("Cheesy Burger", 50, "beef"),
            Burger("Hotdog Burger", 45, "chicken"),
            DeluxeBurger("Deluxe Bacon Burger", 85, "beef", ["bacon", "cheese", "egg"]),
        ]
        self.balance = 0
        self.orders = []

    def show_menu(self):
        print("\n===== WELCOME TO BURGERAN =====")
        for i, item in enumerate(self.menu, 1):
            print(f"{i}. {item.name} - ₱{item.price}")
        print(f"\nYour current balance: ₱{self.balance}\n")

    def add_money(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Your new balance: ₱{self.balance}")
        else:
            print("Invalid amount")

    def buy_burger(self, choice):
        if 1 <= choice <= len(self.menu):
            item = self.menu[choice - 1]
            if self.balance >= item.price:
                self.balance -= item.price
                self.orders.append(item.name)
                print(item.prepare()) 
                print(f"You bought: {item.name}")
                print(f"Remaining balance: ₱{self.balance}")
            else:
                print("Insufficient balance.")
        else:
            print("Invalid choice.")

    def show_orders(self):
        if self.orders:
            print("\nYour orders:")
            for i, o in enumerate(self.orders, 1):
                print(f"{i}. {o}")
        else:
            print("You haven't ordered anything yet.")



def main():
    machine = Burgeran()

    while True:
        print("\n===== BURGERAN MENU =====")
        print("1. Show Menu")
        print("2. Add Money")
        print("3. Buy Burger")
        print("4. Show Orders")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            machine.show_menu()
        elif choice == "2":
            amount = int(input("Enter amount: "))
            machine.add_money(amount)
        elif choice == "3":
            order = int(input("Enter burger number: "))
            machine.buy_burger(order)
        elif choice == "4":
            machine.show_orders()
        elif choice == "5":
            print("Thank you for dining with Burgeran!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
