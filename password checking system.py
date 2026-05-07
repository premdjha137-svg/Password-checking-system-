for i in range(3):
    
    passwords = int(input("Enter your password: "))

    print("Enter your password again")

    password = int(input("Enter your password: "))

    if passwords == password:
        print("you got a pass")
        break 
    else:
        print("Error")