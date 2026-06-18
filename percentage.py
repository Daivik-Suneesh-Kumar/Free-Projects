English = int(input("Enter mark"))
Maths = int(input("Enter mark"))
Science = int(input("Enter mark"))
Hindi = int(input("Enter mark"))
SocialScience = int(input("Enter mark"))

ask = str(input("Do u want to find the percentage"))

total = English+Science+Maths+Hindi+SocialScience
percentage = total/5
if ask == "yes" or ask == "Yes":
    print("The percentage is:",percentage)




