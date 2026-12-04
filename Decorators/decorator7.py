#7 Decorator for Multiplication
def Multiplication(func):
    def wrapper(a,b):
        print("Multiplication is being Performed")
        return func(a,b)
    return wrapper

@Multiplication
def multiply(a,b):
    return a * b 

result = multiply(5,8)
print("Product is: ",result)

