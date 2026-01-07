# methods of dicitionary
a = {
    "shivam" : 100,
    "deepak" : 50,
    "satyam" : 98,
     "list"  : [1,2,3,4,5],
     1 : "harry"
}

# .items()
print(a.items()) # it gives all the key and value pair in the dicitionary

# .keys()
print(a.keys()) # here it will give all the keys present in the dicitionary

# a.update({"":}) # it will update present dicitionary and it can add new key value pair
a.update({"deepak" : 200})
print(a)


# .values() # it will return all values in the dicitionary
print(a.values())

# .get("key") # here it will return value of key 
print(a.get("satyam"))

# if we use a.get("key") and a["key"] both returns the value but if key is not present a["key"] gives error and a.get("key")gives none

# setdefault(key,value) it make new key and value if key is not present
a.setdefault("rishi" , 89)
print(a) 

# pop and pop items


# len() # this method tell length of dicitionary
print(len(a))  


# popitem(key,value) here it is used to remove a key and value from the dicitionary
a.popitem("satyam",98)
print(a)