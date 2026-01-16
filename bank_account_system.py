class BankAccount:
    def __init__(self,name):
        self.name=name
        self.balance=20000 #initial balance
        print("acoount holder's name:",self.name)

    def deposit(self,amount):
        if(amount<0):
            print("invalid deposit amount")
            return
        self.balance+=amount
        self.amount=amount
        print("the balance of the account is :",self.balance)

    def withdraw(self,amount):
        if(amount<0):
            print("invalid withdraw amount")
            return
        if(amount>self.balance):
            print("insufficient amount")
            return
        self.balance-=amount
        self.amount=amount
        print("amount withdrawn:",amount)
        print("remaining balance:",self.balance)

    def showbalance(self):
        print("total balance is :",self.balance)

acc1=BankAccount("jyoti")
acc1.deposit(10000)
print("the deposit amount is:",acc1.amount)
acc1.withdraw(2000)
print("the withdraw amount is :",acc1.amount)
acc1.showbalance()


