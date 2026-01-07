class login():
    def __init__(self,id,__password):
        self.id = id
        self.__password = __password

    def katta(self):
        print(self.__password) # here password can  be acccess in the private



a = login(123,45)
print(a.__password)  # here  it will give password but we want to secure password private we just use (__) two underscore before the attribute which we want to private

a.katta() # if we accces this it will give the password
        