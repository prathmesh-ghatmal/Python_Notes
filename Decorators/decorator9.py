#9. Decorator for Marks
def Student_marks(func):
    def wrapper(marks):
        print("Checking Result")
        return func(marks)
    return wrapper

@Student_marks
def result(marks):
    if marks > 40:
        return "Passed"
    else:
        return "Failed"
    
output = result(80)
print("Student has",output)