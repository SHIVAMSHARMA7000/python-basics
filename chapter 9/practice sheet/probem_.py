# to check twinkle word is present in poem file or not
f = open("poem.txt")
content =  f.read()
if("twinkle" in content):
    print("twinkle is present in poem")
else:
    print("twinkle is not present in the poem")
f.close()