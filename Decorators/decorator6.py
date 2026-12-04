#6 Decorator for Addition
def Addition(func):
    def wrapper(a,b):
        print("Addition is being Performed")
        return func(a,b)
    return wrapper

@Addition
def add(a,b):
    return a + b 

result = add(14,53)
print("Sum is:",result)
