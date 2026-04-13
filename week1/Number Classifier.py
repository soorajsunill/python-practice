try:
    number=int(input("enter a number to check if its  if it's positive, negative, or zero"))
    if number>0:
     print("the number is positive")
    elif number<0:
       print("number is negative")
    else:
       print("the input is zero")

except ValueError:
    print("invalid input!,enter a number")