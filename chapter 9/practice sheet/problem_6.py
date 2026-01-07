# to find python in a mind log 
with open("log.txt") as f :
    word = f.read()
if("python" in word):
    print("python is present in it")
else:
    print("python is not present in this")