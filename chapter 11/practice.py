class account():
    def __init__(self,balance,account_no):
        self.balance = balance
        self.account_no = account_no
        print("Welcome to your account sir !")
        print(f"your  balance is {self.balance}")
    def debit(self,debit):
        self.debit = debit
        self.balance -= self.debit 
        print(f"the {self.debit} is debit from your account \n the left balance is {self.balance}")
        



a = account(10000,9791)
print(a.balance)
a.debit(1000)



    