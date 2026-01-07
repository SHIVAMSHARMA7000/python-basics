# conditional statment is used to give conditon to run a proogram
# three type of conditional statemnets

# example of age 
# it is if else ladder

a = int(input("enter your age : "))
if(a>=18):
    print("you are above 18") # there shpuld be print inside if else lopp by tapping tab
elif(a==0):
    print("you are entering age 0 which is invalid")
elif(a<0):
    print("you are entering negative")
else:
    print("you are below 18")

print("end program")


# here first  if condition check if it is true than code inside if is done ,  otherwiser if strament is false it will go to elif conditons if they ae true then code inside it is print and if it is also false it will go next elif conditon if all the conditon  is false tham else conditon is run and to end the program just escape the conditon.