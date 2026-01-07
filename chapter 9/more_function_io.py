# # f.readlines()  this func read all the lines one by one
# f = open("file.txt")
# a = f.readlines()
# print(a)  # here it will give line ony by one in a list 
# f.close()


# # f.readline()  this func is used to read one line 
# f = open("file.txt")
# a = f.readline() # as many readline is given than it will give line in a list
# print(a)
# f.close()


# readline using while
f = open("file.txt")
line = f.readline()
while line != "":
    print(line)
    line = f.readline()
f.close()

# # "a" it is used to append a file to another file
# str = "hey my name is shivam what your name "
# f = open("file.txt","a")
# l = f.write(str)
# f.close()


# as an a"+"" is used to update "rt" is used to read as text "rb" it is used to read as binary