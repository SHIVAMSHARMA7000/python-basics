# # class method is used to access the class attribute instead of instance attribute
# class employee:
#     name = "shivam"
#     def show(self):
#         print(f"the vlaue of class attribute of name is {self.name}")

# a = employee()
# a.name = "satyam"
# a.show() # here it will show instance attribute insted of class attribute  so we use class attribute 


class employee():
    name = "shivam"
    @classmethod
    def show(cls): # in class method we use cls insted of self it will guive class attribute insted of instance attribute when  constructor is run 
        print(f"the class attribute of name is {cls.name}")

a = employee()
a.name = "deepak"
a.show() # now it will show class attribute insted of instance attribute 