a =(0,1,2,3,4,5,6,7,8,9)
b = (1,2,3,4,5,6)

# count method to count occurence of element
print(a.count(1))

# index method it will return index first time occurence of a element
print(a.index(2))

# we can combine to tuple as string cocatenation
print(a+b)

# we can repeat a tuple using * according to us
print(a*2)

# we can check that individual element is present in our tuple or not
print(1 in a) # it will return true or false 

# len func return length of tuple
print(len(a))

# slicing is also posiible im tuple
print(a[0:4])

# we can unpack a tuple 
a = (1,2,3)
b,c,d = a # here we assign value to b,c,d that are presnt in tuple
print(b,c,d) # it will return 1,2,3