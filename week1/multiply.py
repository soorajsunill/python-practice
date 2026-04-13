try:
    number=int(input("enter a number to get your multiplication table of 1 to 10"))
    for i in range(1,11):
        print(f"{number} x {i} = {number*i}")


except ValueError:
    print("you need to enter a number")