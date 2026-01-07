# program to add a integr float string datatype in a set and check length of it
a = set()
a.add(18)
a.add(19.0)
a.add("18")
print(a)
print(len(a))  # here it show that it take integer and float at same  so the length of set is 2

# in python 1==1.0 both are considered as same