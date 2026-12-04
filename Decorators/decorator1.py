#1 Decorator Before and After
def message_decorator(func):
    def wrapper():
        print("Starting Execution")
        func()
        print("Execution Completed")
    return wrapper

@message_decorator
def display():
    print("Welcome to Python")
 
display()