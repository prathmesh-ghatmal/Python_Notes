# Create a custom exception named InsufficientBalanceError:
# Set balance = 10000.
# Accept a withdrawal amount.
# Raise your custom exception if withdrawal exceeds the balance.
# Otherwise deduct the amount and print the remaining balance.
# Handle your custom exception with except.

class InsufficientBalanceError(Exception):
    pass
try:
    balance = 10000
    withdrawl = int(input("Enter amount to Withdraw:- "))
    if withdrawl >= balance:
        raise InsufficientBalanceError("Insufficient Bank Balance")

except InsufficientBalanceError as e:
    print("Error: ",e)
else:
    Rem_balance = balance - withdrawl
    print("Remaining Balance: ",Rem_balance)
finally:
    print("Balance Checked Successfully")