class employee:
    name =  "javava"  
    language = "python"
    salary = 140000
    def __init__(self,name,salary,language): # constructor is used to give object attribute
     self.name = name
     self.salary = salary
     self.language = language
     print("i am creating an object")  # the method which start with (_) are called dunder mathod and init method call automatically itself
    def get_info(self):  
        print(f"the language is {self.language} and salary is {self.salary}")
    @staticmethod
    def greet(): 
        print("good afternoon shivam")
harry = employee("harry",1300,"javascript") # heere we give instance attribute or object attribute   here harry is object and it is equal to self
print(harry.name,harry.salary)
