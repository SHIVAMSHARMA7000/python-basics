# IF WE COUNT STRING FROM LEFT IT STRT FROM 0 TO FURTHER AND FROM RIGHT IT START FROM -1 IMPORTANT this is called indexing
# SLICING MEANING GETTING A USEFUL PART OF STRING BY SLICING IT ACCORDING TO USE:
A = "SHIVAM" # IF I WANT ONLY IVA FROM THE SHIVAM WE DO SLICING
print(A[2:5]) # start from indexing 2 till 5  and to be remeber 5 excluding so it print IVA

# we can get single charcter by just indexing it
print(A[3])

# using negative slicing
a = "shivam"
print(a[-4:-2]) # here we can mark corresponde positive to avoid negative like shivam s = 0,-6 h = 1,-5  i = 2,-4 further we can interchange if given both give same result
print(a[2:4])   # both will give same result

print(a[:4]) # it means slicing start from 0 to 4
print(a[0:]) # it means slicing strt from 0 to till length of string
print(a[:]) # it means slicing done from 0 to til length of string


#  WE USE SKIP VALUE IN  SLICING THAT HOW MANY CHARCTER WE WANT TO SKIP

print(a[::2]) # here slicing done  from zero to end but by the skip of 2 charcter 
