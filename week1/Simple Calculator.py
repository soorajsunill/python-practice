try:
    firstNumber=float(input("enter your first number"))
    secondNumber=float(input("enter your second number"))
    operation=input("which operation you wanna perform ?operations — add, subtract, multiply, divide").lower()
    if operation == "divide" and secondNumber == 0:
     print("cannot divide by zero")
    elif operation == "add":
       print(f"the answer of {firstNumber}+{secondNumber}={firstNumber+secondNumber}")
    elif operation == "subtract":
       print(f"the answer of {firstNumber}-{secondNumber}={firstNumber-secondNumber}")
    elif operation == "multiply":
       print(f"the answer of {firstNumber}x{secondNumber}={firstNumber*secondNumber}")
    elif operation == "divide":
       print(f"the answer of {firstNumber}/{secondNumber}={firstNumber/secondNumber}") 
    else:
       print("invalid you need to select a operation to calculate")
except ValueError:
    print("invalid input")    