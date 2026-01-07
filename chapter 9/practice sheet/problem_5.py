# # same as problem but we have to give the words here in list 
a = ["lazy","leg"]
with open("file.txt") as f :
    b = f.read()
for word in a :
    b = b.replace(word,"#"*len(word))
with open("file.txt","w") as f:
    f.write(b)



 
