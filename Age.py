
while True:
    Age = int(input("How Old Are You?\n"))
    print("Congratulations! You are" , Age,"years old.")
    if Age < 1:
       print("You are too young")
    elif Age > 50:
        print("You have reached UNC Status")
    else:
        print("Please Enter a Number")
