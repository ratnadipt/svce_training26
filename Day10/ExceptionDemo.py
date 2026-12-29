# Exception Handling Mechanism: try, except, finally keyword.
# In-build exception classes
# Exception, ValueError, TypeError, ZeroDivisionError, IndexError, KeyError, FileNotFountError, AttributeError.


try:
  a = int(input("Enter Number 1 : "))
  b = int(input("Enter Number 2 : "))
  c = a/b
except ValueError as e:  
  print("invalid value.", e)
except ZeroDivisionError as e:
  print("Division by zero", e)
else: 
  print("Result : ", c)

# sample data
# TC1 : 10,20, TC2 : 10,twenty, TC3 : 20, 0