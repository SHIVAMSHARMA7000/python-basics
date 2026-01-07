# if we change self parameter to other what wwil happen
import random
class train():
    def __init__(harry,train_no):
        harry.train_no = train_no
    def get_status(harry):
        print(f"the train no {harry.train_no} is running on time ")
    def book(harry,to,fro):
        print(f"the train no {harry.train_no} to{to} from {fro} price is : {random.randint(2200,8990)} ")

a = train(1997889)
a.get_status()
a.book("rampur","agra")
