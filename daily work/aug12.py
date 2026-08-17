# you have to read a number from the console. 
# tell the user that the number is positive or negative
number = int(input("Enter the number = "))
if number > 0:
    print(number, "is a positive number.")
elif number < 0:
    print(number, "is a negative number.")
else:
    print(number, "is zero.")