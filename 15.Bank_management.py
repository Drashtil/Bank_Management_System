accounts = {}
class Bank_accounts():
    def __init__(self,account_num,name,balance):
        self.account_num = account_num
        self.name = name
        self.balance = balance
        self.history_list = []

    def deposit(self):
        amount = int(input("Enter your amount want to deposit: "))
        self.balance += amount
        self.history_list.append(f"Money deposit ${amount}")
        print("Money deposited successfully")
    
    def withdraw(self):
        amount = int(input("Enter your amount for withdraw: "))
        if amount > self.balance:
            print("Insuffient Balance")
        else:
            self.balance -= amount
            self.history_list.append(f"Money withdraw ${amount}")
            print("Money withdrawed successfully")
    
    def check(self):
        print("Your Balance: ",self.balance)
    def history(self):
        print("Transaction history")
        for item in self.history_list:
            print(item)
    def details(self):
        print("Account number",self.account_num)
        print("Account holder",self.name)
        print("Account balance",self.balance)

def create_account():
    account_num = len(accounts) + 1001
    name = input("Name who wants to take account: ")
    balance = int(input("Enter your intial balance: "))
    account = Bank_accounts(account_num,name,balance)
    accounts[account_num] = account
    print("Account Created successfully")

def view_account():
    if len(accounts) == 0:
        print("No accounts found")
    else:
        for account in accounts.values():
            print(account.account_num,"|",account.name,"|",account.balance)

def find_account():
    account_num = int(input("Enter account number: "))
    if account_num in accounts:
        return accounts[account_num]
    else:
        print("no account found")
        return None

def deposit_money():
    account = find_account()
    if account:
        account.deposit()

def withdraw_money():
    account = find_account()
    if account:
        account.withdraw()

def transaction_history():
    account = find_account()
    if account:
        account.history()

def details_account():
    account = find_account()
    if account:
        account.details()

def check_balance():
    account = find_account()
    if account:
        account.check()

while True:
    print("Bank Management System".center(50, "="))
    print("1.Create account")
    print("2.View account")
    print("3.deposit money")
    print("4.withdraw money")
    print("5.check balance")
    print("6.Account details")
    print("7.Transaction history")
    print("8.exit")
    choice = int(input("Enter your choice from above: "))

    if choice == 1:
        create_account()
    elif choice==2:
        view_account()
    elif choice == 3:
        deposit_money()
    elif choice==4:
        withdraw_money()
    elif choice ==5:
        check_balance()
    elif choice == 6:
        details_account()
    elif choice==7:
        transaction_history()
    elif choice == 8:
        exit()
    else:
        raise ValueError
