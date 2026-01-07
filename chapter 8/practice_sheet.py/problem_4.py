# using recurrsion func print sum of n natural no:
def total(n):
    if n==0:
        return 0
    return n + total(n-1)


a = print(f"{total(5)}")