# 1  first is len() function it gives toal length of string


# length of is string is total character in it
# we can calculate it using len(string)

a = "shivam sharma"
print(len(a)) # here total charcter is 12 but it give 13 bcz space is also included in charcter 

# 2 a.endswith("") this function check that ur string end with given charcter or not 
print(a.endswith("am"))# here it return false bcz string end with ma
print(a.endswith("ma"))# here it return true bcz string end with ma

# 3 a.startswith("") this function check wheter ur string start with given charcter or set of charcter or not
print(a.startswith("shi")) # here it give true bcz it start with shi
print(a.startswith("SHI")) # here it will return false bcz upper case lower case matters in string

# 4 a.capitalize()
print(a.capitalize()) # it capitalize first charcter of string

#5 a.count(" ")  it will count particular charcter occurence in string
print(a.count("h")) 


#6 a.find("word") this func find particular word in a string and give the indexing of it first occurence in string
print(a.find("sharma"))

#7 a.replace(oldword,newword) it will replace all oldword in a string to new word
print(a.replace("h","t"))
print(a.replace("sharma","pandit"))

#8 a.lower() it will convert all string charcter in lower case and a.upper() convert all charcter in upper case
print(a.lower())
print(a.upper())

#9 a.split() this function split the string from the charcter that u enter and the charcter u enter in split disaaper and after comma we can tell that how many charcter to be split
print(a.split("s",1))

#10 a.isdigit() check the given string is digit or not
print(a.isdigit())

#11 a.isalpha check whether all charcter is alphabet or not there is space so it is not alphabet
print(a.isalpha())

#12 a.space check that is all charcter are white space
print(a.isspace())

#13 a.swapcase()  it convert lowercase to uppercase and vice versa
print(a.swapcase())

#14 a.isalnum() it check string is alphabet and numerical
print(a.isalnum())

#15 " ".join(string)  it join all string of list there should be only string in list otherwise it will givwe error
b = ["shivam","deepak"]
print(" ".join(b))

#16 a.title()  capitalise firs charcter of every word
print(a.title())

#17 a.strip(" ") it will remove the strip from index and end 
print(a.strip("s"))

# a.lstrip("") remove only from left and a.rstrip remove only from right
print(a.rstrip("a"))

# a.islower() used to check lower case and a.isupper() to check uppercase
print(a.islower())
print(a.isupper())