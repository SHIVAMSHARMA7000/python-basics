with open("file.txt") as f:
    a = f.readlines()
    print(a) # here we do not need to close the file bcz we are using with func
