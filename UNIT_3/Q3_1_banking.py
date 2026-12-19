# Name: Archana Choure
# Roll No: RU-25-10267
# Unit: 3
# Question: 3.1


class BankAccount:
    # ---------- CLASS VARIABLES (sab objects ke liye common) ----------
    total_accounts = 0
    interest_rate = 4.0          # percent per year

    def __init__(self, account_number, holder, opening_balance=0):
        self._account_number = account_number    # protected (single underscore)
        self.holder = holder                     # public
        self.__balance = opening_balance         # private (double underscore)
        self.transactions = []                   # transaction history
        BankAccount.total_accounts += 1
        self.__log("Account opened", opening_balance)

    # ---------- PRIVATE HELPER ----------
    def __log(self, kind, amount):
        self.transactions.append(f"{kind}: Rs.{amount:.2f} | Balance: Rs.{self.__balance:.2f}")

    # ---------- GETTERS (private balance tak pahunchne ka safe tarika) ----------
    def get_balance(self):
        return self.__balance

    def get_account_number(self):
        return self._account_number

    # ---------- DEPOSIT ----------
    def deposit(self, amount, note="Deposit"):
        if amount <= 0:
            print("Error: Deposit amount must be greater than 0.")
            return False
        self.__balance += amount
        self.__log(note, amount)
        return True

    # ---------- WITHDRAW (overdraft protection) ----------
    def withdraw(self, amount, note="Withdrawal"):
        if amount <= 0:
            print("Error: Withdrawal amount must be greater than 0.")
            return False
        if amount > self.__balance:
            print(f"Error: Insufficient balance! Available: Rs.{self.__balance:.2f}")
            return False
        self.__balance -= amount
        self.__log(note, amount)
        return True

    # ---------- TRANSFER ----------
    def transfer(self, other, amount):
        if other is self:
            print("Error: Cannot transfer to the same account.")
            return False
        if self.withdraw(amount, f"Transfer to {other.get_account_number()}"):
            other.deposit(amount, f"Transfer from {self._account_number}")
            return True
        return False

    # ---------- INTEREST ----------
    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.deposit(interest, "Interest credited")
        return interest

    # ---------- DISPLAY ----------
    def show_details(self):
        print(f"\nAccount No : {self._account_number}")
        print(f"Holder     : {self.holder}")
        print(f"Balance    : Rs.{self.__balance:.2f}")

    def show_history(self):
        print(f"\n--- Transaction History ({self._account_number}) ---")
        for i, t in enumerate(self.transactions, start=1):
            print(f"{i}. {t}")

    # ---------- CLASS METHOD ----------
    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            print("Error: Interest rate cannot be negative.")
            return
        cls.interest_rate = new_rate
        print(f"Interest rate updated to {cls.interest_rate}% for all accounts.")

    # ---------- STATIC METHOD ----------
    @staticmethod
    def is_valid_account_number(number):
        # valid = exactly 10 digits
        return number.isdigit() and len(number) == 10


# ---------- HELPER: account dhundhna ----------
accounts = {}    # {account_number: BankAccount object}


def get_account(prompt="Enter account number: "):
    number = input(prompt)
    if number not in accounts:
        print("Error: Account not found.")
        return None
    return accounts[number]


def read_amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("Error: Please enter a valid number.")
        return None


# ---------- MAIN MENU ----------
while True:
    print("\n========== BANK MENU ==========")
    print("1. Create account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check balance / details")
    print("6. Transaction history")
    print("7. Add interest")
    print("8. Update interest rate")
    print("9. Bank summary")
    print("10. Exit")
    choice = input("Enter your choice (1-10): ")

    if choice == "1":
        number = input("Enter 10-digit account number: ")
        if not BankAccount.is_valid_account_number(number):
            print("Error: Account number must be exactly 10 digits.")
        elif number in accounts:
            print("Error: Account number already exists.")
        else:
            name = input("Enter account holder name: ")
            opening = read_amount("Enter opening balance: ")
            if opening is not None and opening >= 0:
                accounts[number] = BankAccount(number, name, opening)
                print("Account created successfully!")
            else:
                print("Error: Invalid opening balance.")

    elif choice == "2":
        acc = get_account()
        if acc:
            amt = read_amount("Enter amount to deposit: ")
            if amt is not None and acc.deposit(amt):
                print(f"Deposited. New balance: Rs.{acc.get_balance():.2f}")

    elif choice == "3":
        acc = get_account()
        if acc:
            amt = read_amount("Enter amount to withdraw: ")
            if amt is not None and acc.withdraw(amt):
                print(f"Withdrawn. New balance: Rs.{acc.get_balance():.2f}")

    elif choice == "4":
        sender = get_account("Enter SENDER account number: ")
        receiver = get_account("Enter RECEIVER account number: ") if sender else None
        if sender and receiver:
            amt = read_amount("Enter amount to transfer: ")
            if amt is not None and sender.transfer(receiver, amt):
                print("Transfer successful!")
                print(f"Sender balance   : Rs.{sender.get_balance():.2f}")
                print(f"Receiver balance : Rs.{receiver.get_balance():.2f}")

    elif choice == "5":
        acc = get_account()
        if acc:
            acc.show_details()

    elif choice == "6":
        acc = get_account()
        if acc:
            acc.show_history()

    elif choice == "7":
        acc = get_account()
        if acc:
            interest = acc.add_interest()
            print(f"Interest of Rs.{interest:.2f} added at {BankAccount.interest_rate}%.")

    elif choice == "8":
        rate = read_amount("Enter new interest rate (%): ")
        if rate is not None:
            BankAccount.update_interest_rate(rate)

    elif choice == "9":
        print(f"\nTotal accounts in bank : {BankAccount.total_accounts}")
        print(f"Current interest rate  : {BankAccount.interest_rate}%")

    elif choice == "10":
        print("Thank you for banking with us. Bye!")
        break

    else:
        print("Invalid choice, try again.")