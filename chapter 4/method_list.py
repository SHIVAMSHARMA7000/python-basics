# here are some methods for list let suppose a be a list : list method just change the present list but in string new string is returned
a = [0,1,2,3,4,5,6,7,8,9]

# sort method which arrange list in ascending order
a.sort()  # here we first do change in list using method and than we print the list
print(a)

# append method which add element in list to end of list
a.append("shivam")
print(a)

# reverse method this method reverse the present list
a.reverse()
print(a)

# insert method this will add element to desired position in  list
a.insert(2,86) # it means it will add 86 in a list at 2 index
print(a)

# pop method is used to remove element from list using their indexing
a.pop(2) # here it wil remove element which is at 2 index which is 86 now it is removed
print(a)

# here we can assign value to another value
b = a.pop(3)
print(b) # here it will return which value is removed

# remove method is used to remove element by just typing the element which we want to remove
a.remove(8) # here it will removbe 8 from the list 
print(a)

# extend method is used to add another list in a list 
b = [1,2,3]
a.extend(b) # here it will put all element of b in a
print(a)
# it is also possible with string
a.extend("shivam")
print(a)

# max func and min func return min value
print(max(a)) # it will return maximum value in the list
# sum and min func sum return sum of all elemnt in list
print(sum(a)) 


# count function is use to occurence of element in a list
print(a.count(1))

 
# len func
print(len(a))

