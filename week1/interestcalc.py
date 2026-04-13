def calculate_simple_interest():
 Principal=float(input("enter your principle amount"))
 Rate=float(input("enter your interest"))
 Time=float(input("enter your period of time"))
 interest=Principal*Rate*Time/100
 return interest

result=calculate_simple_interest()
print(result)