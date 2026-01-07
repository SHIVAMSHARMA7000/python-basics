class employee:
    name =  "javava"  
    language = "python"
    salary = 140000
    def get_info(self):  # self should be given if we have no use when we create a func in class  if in function we donot give self argument it can be anyh name  it wil give an error
        print(f"the language is {self.language} and salary is {self.salary}")
    @staticmethod
    def greet(): # if we want that we thwere is no object in print and we dont want to give a argument in func we should write @staticmethod
        print("good afternoon shivam")
harry = employee()
harry.get_info()  # hwere we can also give employee.get_info(harry)  both the function call work as same
employee.get_info(harry)
harry.greet()