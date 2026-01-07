# make a class programmers that store information of worker in microsoft
class programmers():
    company = "microsoft"
    def __init__(self,name,salary,pin):
        self.name = name
        self.salary = salary
        self.pin = pin


a = programmers("shivam",1200000,46474756)
b = programmers("rohan",132836,9888)


print(a.salary,a.pin,b.salary,b.name)
    