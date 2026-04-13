try:
    currentBalance=float(input("enter your current balance"))
    choice=input("deposit or widrawal").lower()
    if choice=="deposit":
     depoAmount=float(input("how much amount do you wanna deposit"))
     newBalance=currentBalance+depoAmount
     print("your new balance",newBalance)
    elif choice=="widrawal":
     widrawAmount=float(input("how much amount do you wanna widraw"))
     if currentBalance>=widrawAmount:
      newBalance=currentBalance-widrawAmount
      print(newBalance)
     else:
      print("your balance is low to perform this action")
    else:
     print("enter the correct balance")    
      




except ValueError:
    print("you need to enter a number as your balance")