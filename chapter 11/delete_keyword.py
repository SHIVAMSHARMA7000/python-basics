# delete keyword is used to delete instance object from the memory 

class company():
    def __init__(self,worker):
        self.worker = worker


s1 = company("rajesh")
del s1  # here we delete instnce object created by us
print(s1) # now it will give error that it is not defined

class company():
    def __init__(self,worker):
        self.worker = worker


s1 = company("rajesh")
del s1.worker  # here it will also dlt this 
print(s1.worker)




