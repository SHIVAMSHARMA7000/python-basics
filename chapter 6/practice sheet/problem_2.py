# program to check whether a student pass or fail 
a = int(input("enter the marks out of 100 : "))
b = int(input("enter the marks out of 100 : "))
c = int(input("enter the marks out of 100 : "))
if((a+b+c)/3 >= 40):
    print("you are pass with ",(a+b+c)/2)
elif(a>=33 and b>=33 and c>=33):
    print("you are pass ")
else:
    print("sorry you are fail")