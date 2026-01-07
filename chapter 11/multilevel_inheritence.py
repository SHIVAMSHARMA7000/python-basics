# multilevel inheritence is same as our family chain that any thing that our grandfather have got by our father andd after them by us
class employye:                 
    name = "shivam"            
    salary = 34000
    def __init__(self):
        print("good moring")

class manager(employye):   # here we give the class attribute of employee to manager  
    company = "microsoft"   
    founder = "takle" 

class job_seeker(manager):  # here job_seeker got the attribute of manager and manager has the attribute of employee so overall job_seeker got the atrribute of manager and employee 
    no = 89


b = job_seeker()
print(b.name,b.salary,b.company,b.no)  # here it will also not give ANY ERROR AND RTEURN THE VALUE OF ALL ABOVE CLAS ATTRIBUTES 