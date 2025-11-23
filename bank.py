import re
class BankAccount:
    def __init__(self, account_number, amount=0):
        self.account_number = account_number
        self.amount = amount
        self.balance = 0

    def show_balance(self):
        print(f"Account Number: {self.account_number} - Balance: {self.balance}")

    def depositAmount(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. New Balance: {self.balance}")

    def withdrawAmount(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print(f"Withdrew {amount}. New Balance: {self.balance}")
        else:
            print("Insufficient balance.")
        

if __name__=="__main__":
    u=input("Enter user's account number: ")
    if re.fullmatch(r"\d{5}", u):
        a=int(input("Enter amount to be deposited/withdraw if any: "))
        b=input("Enter transaction type (deposit/withdraw): ")
        obj = BankAccount(u,a)
        if b=="d" and a>0:
            obj.depositAmount(a)
        elif b=="w" and a>0:
            obj.withdrawAmount(a)
        else:
            obj.show_balance()
            print("Thank you for visit us!!.")
    else:
        print("Invalid account number. It must be exactly 5 digits.")