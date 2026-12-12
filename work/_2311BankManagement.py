# class Bank:
#     def __init__(self,name):
#         self.name = name
#         self.balance = 1000
#     def balanceAmount(self):
#         print(f"{self.name} has balance of {self.balance}")
#     def withdraw(self,amount):
#         if self.balance - amount <= 0:
#             print(f"{self.name} has no sufficient money left")
#         else:
#             self.balance -=amount
#             print(f"{self.name} withdraw an amount of {amount} from bank")
#             self.balanceAmount()
#     def deposit(self,amount):
#         self.balance += amount
#         print(f"{self.name} Deposit an amount of {amount} to bank")
#         self.balanceAmount()

# print("Bank Management System")
# name = input("Enter name of customer: ")
# customer1 = Bank(name)
# while True:
#     choice = input("Enter an option \n1.WithDraw\n2.Deposit\n3.Balance\n4.Exit\n")
#     if choice == "1":
#         amount = int(input("Enter the amount to Withdraw: "))
#         customer1.withdraw(amount)
#     elif choice == "2":
#         amount = int(input("Enter the amount to Deposit: "))
#         customer1.deposit(amount)
#     elif choice == "3":
#         customer1.balanceAmount()
#     elif choice == "4":
#         break
#     else:
#         print("Wrong Choice Enter correct choice")
#         continue










import time

class Bank:
    def __init__(self,name):
        self.name = name
        self.balance = 1000.0
        self.withDrawAmount = 0
        self.depositAmount = 0
        self.lastUpdate = time.ctime()
        print(f"The transcations initiated at {self.lastUpdate}")
    def balanceAmount(self):
        self.lastUpdate = time.ctime()
        print(f"{self.name} has balance of {self.balance:.2f}\nLast updated on {self.lastUpdate}")
    def withdraw(self,amount):
        if self.balance - amount <= 0:
            print(f"{self.name} has no sufficient money left")
        else:
            self.balance -=amount
            self.lastUpdate = time.ctime()
            print(f"{self.name} withdraw an amount of {amount} from bank")
            self.balanceAmount()
            self.withDrawAmount = amount
    def deposit(self,amount):
        self.balance += amount
        self.lastUpdate = time.ctime()
        print(f"{self.name} Deposit an amount of {amount} to bank")
        self.balanceAmount()
        self.depositAmount = amount
    def lastWithDraw(self):
        print(f"Last Withdraw amount {self.withDrawAmount}")
    def lastDeposit(self):
        print(f"Last Deposit value {self.depositAmount}")

print("Bank Management System")
name = input("Enter name of customer: ")
customer1 = Bank(name)
while True:
    choice = input("Enter an option \n1.WithDraw\n2.Deposit\n3.Balance\n4.Exit\n")
    if choice == "1":
        amount = float(input("Enter the amount to Withdraw: "))
        customer1.withdraw(amount)
    elif choice == "2":
        amount = float(input("Enter the amount to Deposit: "))
        customer1.deposit(amount)
    elif choice == "3":
        customer1.balanceAmount()
    elif choice == "4":
        customer1.lastDeposit(),customer1.lastWithDraw()
        break
    else:
        print("Wrong Choice Enter correct choice")
        continue
