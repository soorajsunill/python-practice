try:
    secret=7
    while True:
     guess = int(input("guess: "))
     if guess == secret:
        print("correct!")
        break      
     elif guess > secret:
        print("too high")
     else:
        print("too low")

except ValueError:
    print("invalid! its a number so guess a number no other input")