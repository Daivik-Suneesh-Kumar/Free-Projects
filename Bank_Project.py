print("Program is starting.")
ask = str(input("Please enter your account name or sign up!")).lower()
if ask == "sign up":
    ask2 = str(input("Enter account name:"))
    ask3 = str(input("Enter password:"))
    ask4 = str(input("Password and account has been created. Please log in."))
else:
    print("Error.")
ask5 = str(input("Enter account name:"))
if ask5 == ask2:
    ask6 = str(input("Enter password:"))
if ask6 == ask3:
    print("Account login successful")
if ask == "log in":
    ask7 = str(input("Enter account name:"))
if ask7 == ask2:
    ask8 = str(input("Enter password:"))
if ask8 == ask3:
    print("Account login successful.")

