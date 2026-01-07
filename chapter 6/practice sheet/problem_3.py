msg1 = "bsdk"
msg2 = "mc"
msg3 = "bc"

a = input("enter your message : ")
if(msg1 or msg2 or msg3 in a):
    print("this message is spam")
else:
    print("it is not spam")