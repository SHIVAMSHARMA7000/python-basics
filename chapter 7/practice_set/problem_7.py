# to print a pattern  
# '''  *  
#     ***
#    *****'''
n = int(input("enter the no : "))
a = " "
for i in  range (1,n+1):
    print(" "*(n-i),"*"*((2*i)-1))