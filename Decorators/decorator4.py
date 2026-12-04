#4 Predict the Output
def decorator(func):
    def wrapper():
        print("First")
        func()
        print("Last")
    return wrapper

@decorator
def display():
    print("Middle")

display()

# Output
# First
# Middle
# Last