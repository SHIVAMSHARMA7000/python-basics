# add a stactic method greet in problem 2 
class calculator():
    @staticmethod
    def greet():
        print("good day sir !")
    def __init__(self,n):
        self.n = n
    def square(self):
        print(F"the square is {self.n**2}")
        self.n = n
    def cube(self):
        print(F"the cube is {self.n**3}")
        self.n = n
    def squareroot(self):
        print(F"the squareroot is {self.n**(1/2)}")
        

a = calculator(4)
a.squareroot()
a.greet( )