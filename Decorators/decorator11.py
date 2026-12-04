#11 Decorator for a Calculator
def Calculator(func):
    def wrapper(num1,num2):
        print("Calculator Started")
        result = func(num1,num2)
        print(result)
        print("Clculator finished")
    return wrapper

@Calculator
def solution(num1,num2):
    return f'Sum is {num1 + num2}\nDiff is {num1 - num2}\nProduct is {num1 * num2}'

solution(12,8)
