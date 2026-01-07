# # super method is used to access method of parent by child or derived class -
# class employye:                 
#     name = "shivam"            
#     salary = 34000
#     def __init__(self):
#         print("constructor of employee ")

# class manager(employye):   
#     def __init__(self):
#         print("consturcor of managaer")

#     company = "microsoft"   
#     founder = "takle" 

# class job_seeker(manager):
#     def __init__(self):
#         print("constructor of job_seeker")
    
#     no = 89
    


# a = job_seeker()   # here it will give only consturctor of job_seeker but if we want to access the  consturctor of manager we use super
# print(a.name)          


# by using constructor method
class employye:                 
    name = "shivam"            
    salary = 34000
    def __init__(self):
        print("good moring")

class manager(employye):   
    company = "microsoft"   
    founder = "takle" 
    def __init__(self):
        print("constructor of manager")
        super().__init__()

a = manager()  # by using super method it will run both the consturtcor