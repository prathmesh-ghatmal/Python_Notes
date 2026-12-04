try:
    x = int("abc")
    print("A")
except ValueError:
    print("B")
else:
    print("C")
finally:
    print("D")
    
#B
#D