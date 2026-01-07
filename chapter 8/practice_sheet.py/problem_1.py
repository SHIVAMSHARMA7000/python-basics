# using  func find greatest of 3 no
def greatest(a,b,c):
    if(a>=b and a>=c):
        return a
    elif(b>=a and b>=c):
        return b
    else:
        return c
    

a = print(f"the greatest of these three is {greatest(5,7,8)}")