
# Unit 3 - Q3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def __init__(self, acc_no, balance):
        self._acc_no = acc_no
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate(acc_no):
        return len(str(acc_no)) == 10 and str(acc_no).isdigit()

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Amount deposited successfully")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful")
        else:
            print("Insufficient balance or invalid amount")

    def transfer(self, other, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))
            print("Transfer successful")
        else:
            print("Transfer failed")

    def show_balance(self):
        print("Account:", self._acc_no)
        print("Balance:", self.__balance)

    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate

# Main Program
accounts = {}

while True:
    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Update Interest Rate")
    print("7. Show Total Accounts")
    print("8. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        acc = input("Enter 10-digit account number: ")

        if BankAccount.validate(acc) and acc not in accounts:
            balance = float(input("Enter initial balance: "))
            if balance >= 0:
                accounts[acc] = BankAccount(acc, balance)
                print("Account created successfully")
            else:
                print("Invalid balance")
        else:
            print("Invalid or duplicate account number")

    elif choice == 2:
        acc = input("Enter account number: ")
        if acc in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc].deposit(amount)
        else:
            print("Account not found")

    elif choice == 3:
        acc = input("Enter account number: ")
        if acc in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc].withdraw(amount)
        else:
            print("Account not found")

    elif choice == 4:
        a1 = input("Enter sender account: ")
        a2 = input("Enter receiver account: ")

        if a1 in accounts and a2 in accounts and a1 != a2:
            amount = float(input("Enter amount: "))
            accounts[a1].transfer(accounts[a2], amount)
        else:
            print("Invalid accounts")

    elif choice == 5:
        acc = input("Enter account number: ")
        if acc in accounts:
            accounts[acc].show_balance()
        else:
            print("Account not found")

    elif choice == 6:
        rate = float(input("Enter new interest rate: "))
        if rate >= 0:
            BankAccount.update_interest(rate)
            print("Interest rate updated")
        else:
            print("Invalid rate")

    elif choice == 7:
        print("Total Accounts:", BankAccount.total_accounts)
        print("Interest Rate:", BankAccount.interest_rate, "%")

    elif choice == 8:
        print("Thank you for using the bank")
        break

    else:
        print("Invalid choice")
