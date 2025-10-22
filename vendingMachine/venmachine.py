class ven:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        


class VendingMachine:
    def __init__(self):
        self.ven = [
            ven("coke", 50),
            ven("Sprite", 30),
            ven("Royal", 40),
            ven("Chocolate", 60)
        ]
        self.balance = 0
        self.orders = []

    def show_menu(self):
        print("==== WELCOME TO VENDINGSHIT ====")
        for i, ven in enumerate(self.ven):
            print(f"{i}. {ven.name} - {ven.price}")
        print(f"Your current balance: {self.balance}")
    
    def insert_money(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Your current balance: {self.balance}")
        else:
            print("Invalid Input!!!!!!!!!!")
    
    def buy_product(self, choice):
        if 1 <= choice <= len(self.ven):
            ven = self.ven[choice - 1]
            if self.balance >= ven.price:
                self.balance -= ven.price
                self.orders.append(ven)
                print(f"Your order: {ven.name}")
                print(f"Your current balance {self.balance}")
            else:
                print(f"Insufficient Balance {ven.nane} - {ven.price}")
        else:
            print("Invalid Input")
        
    def show_order(self):
        if self.orders:
            print("Your orders are: ")
            for i, ven in enumerate(self.orders, 1):
                print(f"{i}. {ven.name} - {ven.price} PHP")
        else:
            print("You did not order anything yet.")
            


        