#8 Predict the Output

def decorator(func):#This is Decorator Function
    def wrapper(x): #Here is the Inner function in which we are Wrapping Our Code
        print("Before")
        func(x) #Here We are Calling Function
    return wrapper

@decorator #Here We are Using Decorator
def show(x): 
    #This Function is to Diaplay THe output 
    print(x * 2) #The Message or calculation

show(5) #Final Result

# Output
# Before 
# 10