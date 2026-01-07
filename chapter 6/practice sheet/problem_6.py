a = int(input("enter the marks : "))
b = int(input("enter the marks : "))
c = int(input("enter the marks : "))
grade = (a+b+c)/3
if(90<grade<=100):
    print("you are pass with a grade")
elif(80<grade<=90):
    print("you are pass with b grade")
elif(70<grade<=80):
    print("you are pass with c grade")
elif(60<grade<=70):
    print("you are pass with d grade")
else:
    print("you are pass with e grade")
print(f"your percentage is {grade}")