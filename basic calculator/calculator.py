print("welcome to your calculator !!!!!! \n how can i help you ?")
a = float(input("ENTER THE FIRST NO : "))
b = input("CHOOSE THE OPERATOR +,-,*,/ : " )
C = float(input("ENTER THE SECOND NO : "))
if(b == "+"):
    answer = a+C

elif(b == "-"):
    answer = a-C
    
elif(b == "*"):
    answer = a*C
   
elif(b == "/"):
    answer = a/C
    

else:
    print("invalid")
    answer = None
if answer != None :
    print("answer = ",answer)
