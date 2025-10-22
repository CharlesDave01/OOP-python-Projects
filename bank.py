class bankMachine:
    def __init__(self, pin, balance=0):
        self.pin = pin
        self.balance = balance
        self.logged_in = False

    def login(self, entered_pin):
        if entered_pin == self.pin:
            self.logged_in = True
            print("LOGGED IN SUCCESSFUL")
        else:
            print("INCORRECT PIN")

    def check_balance(self):
        if self.logged_in:
            print(f"Your current balance is: {self.balance} PHP")
        else:
            print("⚠️ Please log in first.")
    
    def deposite(self, amount):
        if self.logged_in:
            if amount > 0:
                self.balance += amount
                print(f"✅ You deposited {amount} PHP. New balance: {self.balance} PHP")
            else:
                print("❌ Invalid deposit amount.")
        else:
            print("⚠️ Please log in first.")
    
    def withdraw(self, amount):
        if self.logged_in:
            if 0 < amount < self.balance:
                self.balance -= amount
                print(f"✅ You withdrew {amount} PHP. Remaining balance: {self.balance} PHP")
            else:
                print("❌ Invalid or insufficient funds.")
        else:
            print("⚠️ Please log in first.")

atm = bankMachine(pin="1234", balance=1000)  # Default pin = 1234, balance = 1000

print("=== Welcome to the Bank Machine ===")
entered_pin = input("Enter your PIN: ")
atm.login(entered_pin)


while atm.logged_in:
    print("\nOptions:")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("Choose an option: "))

    if choice == 1:
        atm.check_balance()
    elif choice == 2:
        try:
            amount = int(input("Enter amount to deposit: "))
            atm.deposite(amount)
        except ValueError:
            print("❌ Please enter a valid number.")
    elif choice == 3:
        try:
            amount = int(input("Enter amount to withdraw: "))
            atm.withdraw(amount)
        except ValueError:
            print("❌ Please enter a valid number.")
    elif choice == 4:
        print("👋 Thank you for using the Bank Machine. Goodbye!")
        break
    else:
        print("❌ Invalid choice. Try again.")
