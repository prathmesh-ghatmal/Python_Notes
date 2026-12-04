#5. Decorator with a Name Argument
def simple_greet(func):
    def wrapper(name):
        print("Greeting Started")
        func(name)
    return wrapper

@simple_greet
def message(name):
    print("Hello,",name)
    
message("Nandini")