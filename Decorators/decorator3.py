#3.Applying Decorator without @
def simple_decorator(func):
    def wrapper():
        func()
    return wrapper

def show_message():
    print("I am Nandini Battul\nI am Performing Simple Decorator")
    
message = simple_decorator(show_message)
message()