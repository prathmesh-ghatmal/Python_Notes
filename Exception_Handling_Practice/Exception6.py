try:
    x = 10
    y = 0
    print(x / y)
except ValueError:
    print("Value Error")
except ZeroDivisionError:
    print("Zero Division")
else:
    print("Success")
finally:
    print("Finished")
    
#Zero Division
#Finished