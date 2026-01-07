# instance attribute gets preference over class attribute 
class employee:
    name =  "javava"  
    language = "python"
    salary = 140000

harry = employee()
harry.name = "harry roro" # it is object attribute   or instatnce attribute   so it get prefernce and it presented here
print(harry.name,harry.salary) 