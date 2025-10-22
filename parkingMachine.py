class ParkingMachine:
    def __init__(self, rate_per_hour):
        self.rate_per_hour = rate_per_hour
        self.balance = 0
        self.hours_parked = 0

    def insert_money(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Your balance: {self.balance} PHP")
        else:
            print("Invalid amount: ")
    
    def enter_hours(self, hour):
        self.hours_parked = hour
        print(f"Hours parked: {hour} hours")

    def calculate_fee(self):
        return self.hours_parked * self.rate_per_hour

    def pay_parking(self):
        fee = self.calculate_fee()
        if self.balance >= fee:
            change = self.balance - fee
            print("Payment successfull")
            print(f"Your change: {change} PHP")
        else:
            needed = fee - self.balance
            print(f"Invalid amount, You needed {needed} PHP")
    
    def show_status(self):
        print(f"Hours parked: {self.hours_parked}")
        print(f"Total fee: {self.calculate_fee()} PHP")
        print(f"Balance: {self.balance} PHP")
    

def main():
    machine = ParkingMachine(rate_per_hour=20)

    while True:
        print("\n--- Parking Machine Menu ---")
        print("1. Enter parked hours")
        print("2. Insert money")
        print("3. Show status")
        print("4. Pay parking")
        print("5. Exit")

        choice = input("Enter Your Input: ")

        if choice == "1":
            hour = int(input("Enter how long you would like to park(hour): "))
            machine.enter_hours(hour)

        elif choice == "2":
            amount = int(input("Enter your balance: "))
            machine.insert_money(amount)
        
        elif choice == "3":
            machine.show_status()
        
        elif choice == "4":
            machine.pay_parking()
        
        elif choice == "5":
            print("Thank you for parking with us")
            break
        
        else:
            print("invalid choice")

if __name__ == "__main__":
    main()

                