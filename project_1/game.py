print("welcome to game ! ")
import random
computer = random.choice([0,1,-1])
x = input(" ENTER YOUR CHOICE : ")
y = {"stone":-1,"paper":0,"scissior":1}
reverse_y = {-1:"stone",0:"paper",1:"scissior"}
a = y[x]
print(f" you choose : {reverse_y[a]} \n computer choose : {reverse_y[computer]} ")
if(a==computer):
    print("match draw")
elif(computer==0 and a==1):
    print("you win")
elif(computer==-1 and a==1):
    print("computer win")
elif(computer==0 and a==-1):
    print("computer win")
elif(computer==-1 and a==0):
    print("you win")
elif(computer==1 and a==0):
    print("computer win")
elif(computer==1 and a==-1):
    print("you win")
else:
    print("invalid!")
