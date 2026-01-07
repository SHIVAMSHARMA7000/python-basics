def rem(l,word):
    for item in l :
        if(item==word):
            l.remove(word)
    return print(l)
l = ["shivam","satyam","deepak"]
rem(l,"shivam")
