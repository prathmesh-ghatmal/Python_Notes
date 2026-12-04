# Q6. Write a program
# Accept a number from the user.
# Convert it to an integer.
# Divide 100 by the number.
# Handle invalid input using ValueError.
# Handle division by zero using ZeroDivisionError.
# Print Calculation completed using finally.

try:
    n = int(input("Enter A Number:- "))
    Division = 100 / n
except ValueError:
    print("Enter a Valid Number!")
except ZeroDivisionError:
    print("You Cannot Divide the Number by Zero")
else:
    print("Division is: ",Division)
finally:
    print("Calculation Completed....!")
