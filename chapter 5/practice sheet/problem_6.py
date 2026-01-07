# create a empty dicitionary and take name of 4 friend as key and their favourite languaage as value
c = {}
for i in range (0,5):
    a = input("enter your name : ")
    b = input("enter your facourite language: ")
    c.setdefault(a,b)
print(c)