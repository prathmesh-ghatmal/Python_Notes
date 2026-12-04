#Sample Code
try:
    n = int(input("Enter Number: "))
    divide = 100 / n
    print("Result: ",divide)
except ValueError:
    print("Enetr a Valid Number!")
except ZeroDivisionError:
    print("You Cannot Divide By Zero")