def say_hello():
    print("hello world")

def run():
    say_hello()


name=input("enter your name:")
age=int(input("enter your age:"))
friendname=input("enter friend name:")
class person():
    def __init__(self,name,age,friendname):
        self.name=name
        self.age=age
        self.friendname=friendname
        print(f"hello {self.name} you are {self.age} years old")

    def picnic(self):
        print(self.name, "and",self.friendname,"are going to picnic")

p= person(name,age,friendname)
p.picnic()





    

