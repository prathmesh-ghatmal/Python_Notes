# Create a marks-validation program:
# Accept marks from the user.
# Raise ValueError if marks are below 0 or above 100.
# Print marks if valid.
# Handle the exception with a meaningful message.

print("-----Marks Validation-----")
try:
    marks = int(input("Enter Your Marks:- "))
    if marks < 0 or marks > 100:
        raise ValueError("Enter Valid Marks It should Not be Less than 0 or greater than 100")
except ValueError as e:
    print("Error: ",e)
else:
    print("Marks:- ",marks)
finally:
    print("Exception Handling Completed....!")

    