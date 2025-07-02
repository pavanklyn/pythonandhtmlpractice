#write a program to check whether a number is even or odd
number = int(input("Enter a number: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

    #Using bitwise operator 
    number = int(input("Enter a number: "))
if number & 1 == 0:
    print("Even")
else:
    print("Odd")    

    # code for 18 above are eligible for voting or not
age = int(input("Enter your age: "))
if age >= 18:
    print("Eligible for voting")
else:
    print("Not eligible for voting")