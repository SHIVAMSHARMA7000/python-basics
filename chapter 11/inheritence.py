class employye:                  #  inheritence is when we want a class attribute of another class in another without copying and to save our time 
    name = "shivam"              # inheritence basically work as add a class attribute of existing class to new class
    salary = 34000
    def __init__(self):
        print("good moring")

class manager(employye):  # here by doing this synatx we take the atttribut of employee class to mangager class 
    company = "microsoft"  # here it is an example  of single inheritence 


a = manager()
print(a.name,a.salary,a.company)  #here you can see in manager class we dont define name and salary but we get the value whicch is set in employee class


# threee types of inhertence -
# 1 - single inheritence
# 2 - multiple inheritence
# 3 - multilevel inheritence  


# above example is single inheritence we take a class attribute of a single class or base 





        