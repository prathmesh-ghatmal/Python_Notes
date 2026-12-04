#Q1. Predict the output
try:
    print("A")
    x = 10 / 0
    print("B")
except ZeroDivisionError:
    print("C")
print("D")
#A
#C
#D