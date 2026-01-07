# multiple inhertence are where we take class attribute of more than one classs 
class employye:                 
    name = "shivam"            
    salary = 34000
    def __init__(self):
        print("good moring")

class manager():  
    company = "microsoft"   # here we created two different class one as employee and other as manager 
    founder = "takle"

class runner(employye,manager): # here we give the attribute of employye and manager to runner class by this syntax  
    total = 999999


a = runner()
print(a.founder,a.total,a.name,a.salary) # here it will  not give error because we give the attribute of above class to runner clas 



