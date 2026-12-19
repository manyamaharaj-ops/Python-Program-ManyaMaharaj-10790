
class BankAccount:
    def __init__(self, account_no, name, balance):
        self.account_no = account_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount deposited successfully.")
        else:
            print("Invalid amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print("Amount withdrawn successfully.")

    def display(self):
        print("Account Number:", self.account_no)
        print("Account Holder:", self.name)
        print("Balance:", self.balance)


accounts = {}

while True:
    print("\n--- BANK MANAGEMENT SYSTEM ---")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Display Account")
    print("5. Display All Accounts")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            print("Account already exists.")
        else:
            name = input("Enter account holder name: ")
            balance = float(input("Enter opening balance: "))

            if balance < 0:
                print("Invalid balance.")
            else:
                accounts[acc_no] = BankAccount(acc_no, name, balance)
                print("Account created successfully.")

    elif choice == "2":
        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            amount = float(input("Enter deposit amount: "))
            accounts[acc_no].deposit(amount)
        else:
            print("Account not found.")

    elif choice == "3":
        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            amount = float(input("Enter withdrawal amount: "))
            accounts[acc_no].withdraw(amount)
        else:
            print("Account not found.")

    elif choice == "4":
        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            accounts[acc_no].display()
        else:
            print("Account not found.")

    elif choice == "5":
        if accounts:
            for account in accounts.values():
                account.display()
                print("----------------")
        else:
            print("No accounts available.")

    elif choice == "6":
        print("Thank you for using Bank Management System.")
        break

    else:
        print("Invalid choice. Try again.")

