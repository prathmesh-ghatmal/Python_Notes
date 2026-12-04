# Q7. Write a program
# Write a driving-license eligibility program:
# Accept the user's age.
# If age is less than 18, raise a ValueError.
# Handle the exception and print an appropriate message.
# Otherwise, display Eligible for driving license.

print("Driving License Eligibility")
try:
    age = int(input("Enter Your Age:- "))
    if age < 18:
        raise ValueError("Age Cannot be Less than 18")
except ValueError as a:
    print("Error:- ",a)
else:
    print("Eligible for Driving License")