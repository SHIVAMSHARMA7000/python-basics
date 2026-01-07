# if in this program 2 name has  same language what will happen
c = {}
for i in range (0,5):
    a = input("enter your name : ")
    b = input("enter your facourite language: ")
    c.setdefault(a,b)
print(c)  # here no chnage happen if 2 key has same value

# if we do this with set default the first avlue enter to a first key that is repeated is print second is neglected
# if we use update it will update the new key and print the value of that key