class BankAccount:
    def __init__(self, initial_balance):
        self.balance = initial_balance

    def check_balance(self):
        print(f"Current Balance: ₹{self.balance}")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposit successful!")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient balance or invalid amount.")


class ATM:
    def __init__(self, account):
        self.account = account

    def start(self):
        while True:
            print("\n=== ATM MENU ===")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.account.check_balance()
            elif choice == "2":
                try:
                    amount = float(input("Enter deposit amount: "))
                    self.account.deposit(amount)
                except ValueError:
                    print("Enter valid amount!")
            elif choice == "3":
                try:
                    amount = float(input("Enter withdrawal amount: "))
                    self.account.withdraw(amount)
                except ValueError:
                    print("Enter valid amount!")
            elif choice == "4":
                print("Thank you for using ATM!")
                break
            else:
                print("Invalid choice. Try again.")


if __name__ == "__main__":
    account = BankAccount(10000)
    atm = ATM(account)
    atm.start()