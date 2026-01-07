# to make a class train whicch has it fair staus etc
import random
class train():
    def __init__(self,train_no):
        self.train_no = train_no
    def get_status(self):
        print(f"the train no {self.train_no} is running on time ")
    def book(self,to,fro):
        print(f"the train no {self.train_no} to{to} from {fro} price is : {random.randint(2200,8990)} ")

a = train(1997889)
a.get_status()
a.book("rampur","agra")
