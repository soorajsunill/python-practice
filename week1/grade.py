try:
    mark=float(input("enter your mark"))
    if mark<0 or mark>100:
      print ("invalid mark.enter betweeen 0 to 100")
    elif mark>=90:
     print("a grade")
    elif mark>79 and mark<90:
     print("b grade")
    elif mark>69 and mark<81:
     print("grade c")
    else:
      print("grade f")
except ValueError:
    print("invalid! please enter a number")