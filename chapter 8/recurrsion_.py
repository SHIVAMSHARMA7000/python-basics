# recurssion is used to to task many time as a loop in fuc in this func call it by self
def factorial(n):
    if n==0 or n==1:
        return 1
    return n*factorial(n-1)


a = print(f"{factorial(5)}")  