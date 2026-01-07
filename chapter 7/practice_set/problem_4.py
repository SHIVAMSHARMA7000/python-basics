# program to check whtert given no is prime or not 
a = int(input("enter the no : "))
for i in range (2,a):
    if(a%i==0):
        print(f"{a} is  composite no ")
        break
else:
    print(f"{a} it is  an prime no")

    