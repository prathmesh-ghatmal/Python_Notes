#10 Decorator for Even or Odd
def decorator(func):
    def wrapper(num):
        print("Number Checking Started")
        return func(num)
    return wrapper

@decorator
def odd_even(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

result = odd_even(23)
print(result)
    
    
