# program to find greatest of 4 no 
a = int(input("enter the no : "))
b = int(input("enter the no : "))
c = int(input("enter the no : "))
d = int(input("enter the no : "))
if(a>=b and a>=c and a>d):
    print(f"{a} is the greatest")
elif(b>=a and b>=c and b>=d):
    print(f"{b} is the greatest")
elif(c>=a and c>=b and c>=d):
    print(f"{c} is the greatest")
else:
    print(f"{d} is the geratest")
