# Question: 3.1 - Multi-Account Banking Application
#Gunjan_Rokade_10537

class BankAccount:
    total_accounts = 0          # class variables
    interest_rate = 4.0
 
    def __init__(self, acc_no, holder, balance=0.0):
        self._acc_no = acc_no           # protected
        self.holder = holder
        self.__balance = balance        # private
        self.history = [f"Account opened with {balance}"]
        BankAccount.total_accounts += 1
 
    @property
    def acc_no(self):
        return self._acc_no
 
    def get_balance(self):
        return self.__balance
 
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive.")
            return False
        self.__balance += amount
        self.history.append(f"Deposited {amount}")
        return True
 
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be positive.")
            return False
        if amount > self.__balance:                 # overdraft protection
            print("Insufficient funds! Overdraft not allowed.")
            return False
        self.__balance -= amount
        self.history.append(f"Withdrew {amount}")
        return True
 
    def transfer(self, other, amount):
        if self.withdraw(amount):
            other.deposit(amount)
            self.history.append(f"Transferred {amount} to {other.acc_no}")
            other.history.append(f"Received {amount} from {self.acc_no}")
            print("Transfer successful.")
 
    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.deposit(interest)
 
    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate
 
    @staticmethod
    def is_valid_acc_no(acc_no):
        return acc_no.isdigit() and len(acc_no) == 6
 
    def __str__(self):
        return f"[{self._acc_no}] {self.holder} - Balance: {self.__balance:.2f}"
 
 
accounts = {}
 
 
def find(prompt="Account no: "):
    acc = accounts.get(input(prompt))
    if acc is None:
        print("Account not found.")
    return acc
 
 
while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.History 6.Show all")
    print("7.Add interest 8.Change interest rate 9.Exit")
    ch = input("Choice: ")
    if ch == "1":
        no = input("New 6-digit account no: ")
        if not BankAccount.is_valid_acc_no(no) or no in accounts:
            print("Invalid or duplicate account number.")
            continue
        accounts[no] = BankAccount(no, input("Holder name: "), float(input("Opening balance: ")))
        print("Account created.")
    elif ch in ("2", "3"):
        acc = find()
        if acc:
            amt = float(input("Amount: "))
            acc.deposit(amt) if ch == "2" else acc.withdraw(amt)
            print(acc)
    elif ch == "4":
        src, dst = find("From account: "), find("To account: ")
        if src and dst:
            src.transfer(dst, float(input("Amount: ")))
    elif ch == "5":
        acc = find()
        if acc:
            print(*acc.history, sep="\n")
    elif ch == "6":
        for a in accounts.values():
            print(a)
        print("Total accounts:", BankAccount.total_accounts)
    elif ch == "7":
        acc = find()
        if acc:
            acc.add_interest()
            print(acc)
    elif ch == "8":
        BankAccount.set_interest_rate(float(input("New rate %: ")))
        print("Rate updated to", BankAccount.interest_rate)
    elif ch == "9":
        break
    else:
        print("Invalid choice.")

