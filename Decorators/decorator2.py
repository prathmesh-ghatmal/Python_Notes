#2 Decorator For Student Details
def Student_Details(func):
    def wrapper(name,div):
        print("Student Information")
        func(name,div)
    return wrapper

@Student_Details
def display(name,div):
    print("Student Name:",name)
    print("Dividion:",div)
    
display("Nandini","A")
    
        