#12 Decorator for Login Message
def Login_Details(func):
    def wrapper(username):
        print("Verifying User")
        func(username)
    return wrapper

@Login_Details
def display(username):
    print("Welcome,",username)
    
display("nandinibattul11")