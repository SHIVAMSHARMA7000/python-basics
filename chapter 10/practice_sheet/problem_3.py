# create a class and give attriburte a = 4 and than change it with object o.a = 0 does it chage or afffect the class attribute 
class demo():
    a = 4

o = demo()
o.a = 3 # herwe we are giving instance atttribute which chage the value but  nopt the class attribute
print(o.a)
print(demo.a)
