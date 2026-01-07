# when we do some task all thing is storeed in ram which is volatilw and all the memory will lost so we create files

# so by python we can read file and write file by code


f = open("file.txt","r")  # it is syntax to open a file in first "path of file" and in "r" stand for read
a =  print(f.read())
f.close()



f = open("file.txt","w") # here w stand for write in file
f.write("my name is shivam sharma") # by this all text inside add to our file it can be repeat as many as we want
f.write("my name is shivam sharma")
f.write("my name is shivam sharma")
f.close()






