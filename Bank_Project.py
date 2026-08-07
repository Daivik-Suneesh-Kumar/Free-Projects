print("Program is starting.")
ask = str(input("Please enter your account name or sign up!")).lower()
if ask == "sign up":
    ask2 = str(input("Enter account name:"))
    ask3 = str(input("Enter password:"))
    ask4 = str(input("Password and account have been created. Please log in."))
    ask5 = str(input("Please enter your account name or sign up!")).lower()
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
ask9 = str(input("Do you want to deposit or withdraw?"))
if ask9 == "Deposit" or ask9 == "deposit":
    ask10 = int(input("How much money is in your account"))
    ask11 = int(input("How much money should be deposited?"))
    print(ask11,"Money has been deposited.")
if ask9 == "withdraw" or ask9 == "Withdraw":
    ask10 = int(input("How much money is in your account"))
    ask11 = int(input("How much money should be withdrawn?"))
    print(ask11,"Money has been withdrawn.")
