def decorator(x):
    
    def wrapper():
        print("this is 1st line of decorator function")
        x()
        print("this is last line of decorator function")
    return wrapper

@decorator
def myfunction():
    print("this is a part of my function")
myfunction()


#generator
def count_up(n):
    for i in range(n):
        yield i

for num in count_up(5):
    print(num)